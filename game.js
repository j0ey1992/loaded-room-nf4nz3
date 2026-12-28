// Two people of the hotel keep the shop open.
Loaded.on("start", () => {
  Loaded.add("cashier", "lioness", { x: 4, y: 8, dir: 4 });
  Loaded.add("baker", "rook", { x: 13, y: 1, dir: 4 });
  Loaded.say("Welcome to Moonmelon Market. Open late!");
});
Loaded.on("interact", ({ object }) => {
  if (object.id.startsWith("till")) { Loaded.sound("tick", 1.6); Loaded.move("cashier", { pose: "wave" }); }
  if (object.id === "bakery") Loaded.move("baker", { pose: "wave" });
  if (object.id === "gumball") Loaded.sound("pop");
});
