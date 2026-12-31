* IHP SG13G2 symbol smoke netlist
* @RNL(type="header") { @VERSION("0.4"); @USE-PACKAGE(name="pdk-ihp-sg13g2",version="0.2",path="symbols.rnl"); }
VDD vdd 0 1.2
VIN in 0 0
M1 out in 0 0 sg13_lv_nmos w=0.64u l=0.13u
M2 out in vdd vdd sg13_lv_pmos w=1.28u l=0.13u
* @RNL { #M1 @SET-SYMBOL(terminals=["D","G","S","B"]) $IHP_SG13G2_sg13_lv_nmos; #M1 @PLACE(0, 0); #M2 @SET-SYMBOL(terminals=["D","G","S","B"]) $IHP_SG13G2_sg13_lv_pmos; #M2 @PLACE(8, 0); }
.end


