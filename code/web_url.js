const address = new URL("https://example.org/learn?topic=networks");
console.log(address.protocol);
console.log(address.hostname);
console.log(address.searchParams.get("topic"));
