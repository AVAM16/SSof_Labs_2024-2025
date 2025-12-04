# Challenge `Short Local Read` writeup

- Vulnerability: Format String
- Where: `printf` function
- Impact: Allows to read memory from the computer
- NOTE: Just like the previous challenge. But now using positional arguments

## Steps to reproduce

1. Give executable permission to the binary
2. `gdb 02_local_short_read`
3. `break vuln`
4. `run`
5. `next` 
    Should see something like this:
    ```
    ─────────────────────────────────────────────────────────────────────────[ STACK ]─────────────────────────────────────────────────────────────────────────
    00:0000│ esp 0xffffcf20 —▸ 0x804c000 (_GLOBAL_OFFSET_TABLE_) —▸ 0x804bf14 (_DYNAMIC) ◂— 1
    01:0004│-014 0xffffcf24 —▸ 0x8049380 (__libc_csu_init) ◂— endbr32 
    02:0008│-010 0xffffcf28 —▸ 0xf7ffcb60 (_rtld_global_ro) ◂— 0
    03:000c│-00c 0xffffcf2c —▸ 0x804d1a0 ◂— 'STT{The_correct_flag_is_on_the_server}'
    04:0010│-008 0xffffcf30 ◂— 0
    05:0014│-004 0xffffcf34 —▸ 0x804c000 (_GLOBAL_OFFSET_TABLE_) —▸ 0x804bf14 (_DYNAMIC) ◂— 1
    06:0018│ ebp 0xffffcf38 —▸ 0xffffcf48 ◂— 0
    07:001c│+004 0xffffcf3c —▸ 0x804935f (main+58) ◂— mov eax, 0
    ```
6. Run the python script with to check the value of the 7th element in the stack

[(POC)](Short_Local_Read.py)
