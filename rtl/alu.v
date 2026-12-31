module alu ( 
    input [63:0] a, 
    input [63:0] b, 
    input [3:0] alu_op, 
    output reg [63:0] result, 
    output zero

); 

always @(*) begin 
    case(alu_op) 
        4'b0000: result = a & b; // AND
        4'b0001: result = a | b; // OR
        4'b0010: result = a + b; // ADD
        4'b0110: result = a - b; // SUB
        default: result = 64'd0; 
    endcase     
end 

assign zero = (result  == 0); 

endmodule 