#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <vpi_user.h>

static int next_cycles;
static unsigned next_buttons;
static char command[80];

static vpiHandle handle(const char *name)
{
    return vpi_handle_by_name((PLI_BYTE8 *)name, NULL);
}

static int validate_port(const char *name, unsigned width)
{
    char path[96];
    snprintf(path, sizeof(path), "tang_lab.dut.%s", name);
    vpiHandle port = handle(path);
    return port && vpi_get(vpiSize, port) == (int)width;
}

static PLI_INT32 verify_call(PLI_BYTE8 *unused)
{
    (void)unused;
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle args = vpi_iterate(vpiArgument, call);
    vpiHandle arg;
    while ((arg = vpi_scan(args))) {
        s_vpi_value value = {.format = vpiStringVal};
        vpi_get_value(arg, &value);
        char name[64];
        unsigned width;
        if (sscanf(value.value.str, "%63[^:]:%u", name, &width) != 2 ||
            !validate_port(name, width)) {
            fprintf(stderr, "VPI could not verify DUT port %s\n", value.value.str);
            exit(1);
        }
    }
    return 0;
}

static PLI_INT32 exchange(p_cb_data unused)
{
    (void)unused;
    s_vpi_time time = {.type = vpiSimTime};
    s_vpi_value leds = {.format = vpiBinStrVal};
    s_vpi_value cycles = {.format = vpiVectorVal};
    s_vpi_value inputs = {.format = vpiIntVal};
    vpi_get_time(NULL, &time);
    vpi_get_value(handle("tang_lab.total_cycles"), &cycles);
    uint64_t cycle_count = ((uint64_t)(uint32_t)cycles.value.vector[1].aval << 32) |
                           (uint32_t)cycles.value.vector[0].aval;
    vpi_get_value(handle("tang_lab.buttons"), &inputs);
    vpi_get_value(handle("tang_lab.leds"), &leds);
    printf("LAB {\"time_fs\":%" PRIu64 ",\"cycles\":%" PRIu64
           ",\"buttons\":%d,\"leds\":\"%s\"}\n",
           ((uint64_t)time.high << 32) | time.low, cycle_count,
           inputs.value.integer, leds.value.str);
    fflush(stdout);
    char trailing;
    if (!fgets(command, sizeof(command), stdin) || strcmp(command, "quit\n") == 0) {
        next_cycles = -1;
    } else if (sscanf(command, "%d %u %c", &next_cycles, &next_buttons, &trailing) != 2 ||
               next_cycles < 0 || next_cycles > 2000000 || next_buttons > 3) {
        fprintf(stderr, "Invalid simulator command\n");
        exit(1);
    }
    return 0;
}

static PLI_INT32 sample_call(PLI_BYTE8 *unused)
{
    (void)unused;
    static s_vpi_time time = {.type = vpiSimTime};
    s_cb_data callback = {.reason = cbReadOnlySynch, .cb_rtn = exchange, .time = &time};
    vpi_free_object(vpi_register_cb(&callback));
    return 0;
}

static PLI_INT32 command_call(PLI_BYTE8 *kind)
{
    s_vpi_value result = {
        .format = vpiIntVal,
        .value.integer = *kind == 'c' ? next_cycles : (int)next_buttons
    };
    vpi_put_value(vpi_handle(vpiSysTfCall, NULL), &result, NULL, vpiNoDelay);
    return 0;
}

static void register_task(char *name, PLI_INT32 (*call)(PLI_BYTE8 *))
{
    s_vpi_systf_data task = {.type = vpiSysTask, .tfname = name, .calltf = call};
    vpi_register_systf(&task);
}

static void register_function(char *name, char *kind)
{
    s_vpi_systf_data function = {
        .type = vpiSysFunc, .sysfunctype = vpiIntFunc, .tfname = name,
        .calltf = command_call, .user_data = (PLI_BYTE8 *)kind
    };
    vpi_register_systf(&function);
}

static void register_bridge(void)
{
    register_task("$lab_verify", verify_call);
    register_task("$lab_sample", sample_call);
    register_function("$lab_cycles", "cycles");
    register_function("$lab_buttons", "buttons");
}

void (*vlog_startup_routines[])(void) = {register_bridge, NULL};
