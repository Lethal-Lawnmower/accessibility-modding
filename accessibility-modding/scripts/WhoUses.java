import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import java.util.*;
public class WhoUses extends GhidraScript {
  public void run() throws Exception {
    String want = getScriptArgs()[0]; int found = 0;
    DecompInterface d = new DecompInterface(); d.openProgram(currentProgram);
    Set<Function> todo = new LinkedHashSet<>();
    DataIterator it = currentProgram.getListing().getDefinedData(true);
    while (it.hasNext()) { Data x = it.next();
      if (!x.hasStringValue() || !String.valueOf(x.getValue()).contains(want)) continue;
      found++; println("TEXT " + x.getAddress() + " " + x.getValue());
      for (Reference r : getReferencesTo(x.getAddress())) {
        Function f = getFunctionContaining(r.getFromAddress());
        println("  USED AT " + r.getFromAddress() + (f == null ? " (data table)" : " in " + f.getName()));
        if (f != null) todo.add(f);
        else for (Reference q : getReferencesTo(r.getFromAddress())) { Function g = getFunctionContaining(q.getFromAddress());
          if (g != null) { println("    TABLE READ BY " + g.getName()); todo.add(g); } } } }
    for (Function f : todo) { println("CODE " + f.getName() + " callers=" + f.getCallingFunctions(monitor).size());
      DecompileResults c = d.decompileFunction(f, 60, monitor);
      println(c.getDecompiledFunction() == null ? "  NO CODE, Ghidra could not decompile this one" : c.getDecompiledFunction().getC()); }
    println("DONE found=" + found);
  }
}
