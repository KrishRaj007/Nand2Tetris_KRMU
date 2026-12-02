// Q4: Memory-Mapped I/O Demo (Keyboard Read + Screen Write)
// Polls KBD (RAM[24576] / 0x6000).
// If a key is pressed (D != 0), writes -1 (16 black pixels: 0xFFFF) to SCREEN[0] (RAM[16384] / 0x4000).
// Otherwise writes 0 (16 white pixels: 0x0000) to SCREEN[0].

(LOOP)
@KBD
D=M
@DRAW_BLACK
D;JNE

@SCREEN
M=0
@LOOP
0;JMP

(DRAW_BLACK)
@SCREEN
M=-1
@LOOP
0;JMP
