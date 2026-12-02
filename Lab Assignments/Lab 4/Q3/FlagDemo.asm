// Q3: ALU Flag Criticality Demo (zr and ng)
// Computes 5 - 5 = 0 and jumps to PASS using D;JEQ (requires zr == 1).
// If zr flag logic were broken (stuck at 0), execution falls through and writes R0 = 999 (FAIL).

@5
D=A
@5
D=D-A

@PASS
D;JEQ

// Fallthrough path (only reached if zr flag logic fails)
@999
D=A
@R0
M=D
@END
0;JMP

(PASS)
@1
D=A
@R0
M=D

(END)
@END
0;JMP
