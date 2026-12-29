function averagePositive(numbers) {
  let sum = 0;
  let count = 0;
  for (const num of numbers) {
    if (num > 0) {
      sum += num;
      count++;
    }
  }
  return count === 0 ? 0 : sum / count;
}

console.log(averagePositive([2, 4, -6, 6]));
console.log(averagePositive([]));
console.log(averagePositive([-1, -2]));
