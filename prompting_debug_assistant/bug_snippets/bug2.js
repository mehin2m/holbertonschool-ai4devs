function averagePositive(numbers) {
  let sum = 0;
  let count = 0;
  for (const num of numbers) {
    if (num > 0) {
      sum += num;
    }
    count++;
  }
  return sum / count;
}

console.log(averagePositive([2, 4, -6, 6]));
console.log(averagePositive([]));
