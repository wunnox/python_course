import memory_profiler as mp


@mp.profile
def count_primes(start, end):
    count = 0
    for number in range(max(2, start), end + 1):
        count += 1
        for divisor in range(2, number):
            if number % divisor == 0:
                count -= 1
                break
    return count


if __name__ == "__main__":
    count = count_primes(1, 300)
    print(f"Gefundene Primzahlen: {count}")
