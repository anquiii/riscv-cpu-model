module tb_alu;
    reg  [63:0] a, b;
    reg  [3:0]  alu_op;
    wire [63:0] result;
    wire        zero;
    integer     errors = 0;

    alu dut (.a(a), .b(b), .alu_op(alu_op), .result(result), .zero(zero));

    task check(input [63:0] exp_result, input exp_zero);
        begin
            #1;    // give the outputs time to settle
            if (result !== exp_result || zero !== exp_zero) begin
                errors = errors + 1;
                $display("FAIL op=%b a=%0d b=%0d: got %0d zero=%b, expected %0d zero=%b",
                         alu_op, a, b, $signed(result), zero, $signed(exp_result), exp_zero);
            end
        end
    endtask

    initial begin
        a = 5; b = 7; alu_op = 4'b0010; check(12, 0);    // 5 + 7
        // add the other six here
        a = 7; b = 5; alu_op = 4'b0110; check(2,0);   // 7 - 5 = 2
        a = 5; b = 7; alu_op = 4'b0110; check(-2,0);  // 5 - 7 = -2
        a = 6; b = 6; alu_op = 4'b0110; check(0,1);  // 6 - 6 = 0 
        a = 5; b = 7; alu_op = 4'b0000; check(5,0); // 5 & 7 = 5
        a = 5; b = 7; alu_op = 4'b0001; check(7,0); // 5 | 7 = 7
        a = 12; b = -2; alu_op = 4'b0010; check(10,0); // 12 + (-2) = 10 

        if (errors == 0) $display("PASS");
        else             $display("FAIL: %0d errors", errors);
        $finish;
    end
endmodule