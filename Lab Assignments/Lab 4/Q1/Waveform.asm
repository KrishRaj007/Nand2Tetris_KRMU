// Q1: Waveform Analysis Sample Program
// Traces ALU and control signals across 6+ clock cycles.

@5
D=A

@5
D=D-A

@ZERO
D;JEQ

@999
D=A

(ZERO)
@ZERO
0;JMP
