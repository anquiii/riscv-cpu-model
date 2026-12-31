module tb_regfile;
    reg         clk = 0, rstn = 0, wr_en = 0;
    reg  [4:0]  rs1 = 0, rs2 = 0, rd = 0;
    reg  [63:0] wr_data = 0;
    wire [63:0] rdata1, rdata2;
    integer     errors = 0;

    regfile dut (.clk(clk), .rstn(rstn), .wr_en(wr_en), .rs1(rs1), .rs2(rs2), .rd(rd),
                 .wr_data(wr_data), .rdata1(rdata1), .rdata2(rdata2));

    always #5 clk = ~clk;

    task write_reg(input [4:0] r, input [63:0] value);
        begin
            @(negedge clk); wr_en = 1; rd = r; wr_data = value;
            @(negedge clk); wr_en = 0;
        end
    endtask

    task check(input integer test, input [63:0] got, input [63:0] expected);
        if (got !== expected) begin
            errors = errors + 1;
            $display("FAIL at time %0t for test %0d: got %0d, expected %0d", $time, test, got, expected);
        end
    endtask

    initial begin
        repeat (2) @(negedge clk);
        rstn = 1;

        rs1 = 5; #1 check(1, rdata1, 0); // 1. zero after reset

        write_reg(5, 42);
        rs1 = 5; #1 check(2, rdata1, 42); // 2. write, then read back

        // add tests 3 to 5 here

        write_reg(6, 99);    // 3. Write 99 into x6, read back
        rs1 = 6; #1 check(3, rdata1, 99); 

        wr_en = 0; rd = 5; wr_data = 7;
        @(negedge clk); 
        rs1 = 5; #1 check(4, rdata1, 42); // 4. Write into 5 when wr_en is off

        write_reg(0,123); // 5. Write 123 to x0, read x0
        rs1 = 0; #1 check(5, rdata1, 0); 



        if (errors == 0) $display("PASS");
        else             $display("FAIL: %0d errors", errors);
        $finish;
    end
endmodule

