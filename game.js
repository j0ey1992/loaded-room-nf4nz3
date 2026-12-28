// The staff of the supermarket.
Loaded.on("start", () => {
  Loaded.add("cashier1", "lioness", { x: 3, y: 12, dir: 2 });
  Loaded.add("cashier3", "sola", { x: 9, y: 12, dir: 2 });
  Loaded.add("baker", "rook", { x: 15, y: 1, dir: 4 });
  Loaded.say("Welcome to the supermarket!");
});
Loaded.on("interact", ({ object }) => {
  if (object.id.startsWith("till")) Loaded.sound("tick", 1.6);
  if (object.id === "till-1") Loaded.move("cashier1", { pose: "wave" });
  if (object.id === "till-3") Loaded.move("cashier3", { pose: "wave" });
  if (object.id === "bakery") Loaded.move("baker", { pose: "wave" });
  if (object.id === "gumball") Loaded.sound("pop");
});
