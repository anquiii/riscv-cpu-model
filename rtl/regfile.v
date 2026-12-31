module regfile ( 
    input wire clk, rstn, 
    input wire wr_en, 
    input wire [4:0] rs1, rs2, 
    input wire [4:0] rd, 
    input wire [63:0] wr_data, 
    output [63:0] rdata1, rdata2
);


reg [63:0] regs [0:31]; // 32 registers of 64 bits 
integer i; 

always @(posedge clk or negedge rstn) begin
    if (!rstn) begin 
        for (i=0; i<32; i=i+1) begin 
            regs[i] <= 64'd0; 
        end 
    end
    else if (wr_en && (rd != 5'd0)) begin
            regs[rd] <= wr_data; 
        
    end

    end 

    assign rdata1 = regs[rs1]; 
    assign rdata2 = regs[rs2];

endmodule 

    

