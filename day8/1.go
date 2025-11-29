package main

import (
    "bufio"
    "fmt"
	"os"
)

func valid(antinode []int, antennas [][]rune) bool {
	return antinode[0] >= 0 && antinode[0] < len(antennas) && antinode[1] >= 0 && antinode[1] < len(antennas[0])
}

func markAntinodes(nodes [][]int, antennas [][]rune) {
	for i := 0; i < len(nodes); i++ {
		for j := i + 1; j < len(nodes); j++ {
			diff := []int{nodes[j][0] - nodes[i][0], nodes[j][1] - nodes[i][1]}
			for curr := []int{nodes[j][0], nodes[j][1]}; valid(curr, antennas); {
				antennas[curr[0]][curr[1]] = '#'
				curr[0] += diff[0]
				curr[1] += diff[1]
			}
			for curr := []int{nodes[i][0], nodes[i][1]}; valid(curr, antennas); {
				antennas[curr[0]][curr[1]] = '#'
				curr[0] -= diff[0]
				curr[1] -= diff[1]
			}
		}
	}
}

func main() {
	reader := bufio.NewReader(os.Stdin)
	var antennas [][]rune
	for line, err := reader.ReadString('\n'); err == nil; line, err = reader.ReadString('\n') {
		if len(line) == 1 {
			continue
		}
		antennas = append(antennas, []rune(line[0:len(line) - 1]))
	}

	frequencies := make(map[rune][][]int)
	for i, row := range antennas {
		for j, antenna := range row {
			if antenna == '.' {
				continue
			}

			if _, ok := frequencies[antenna]; !ok {
				frequencies[antenna] = [][]int{}
			}
			frequencies[antenna] = append(frequencies[antenna], []int{i, j})
		}
	}
	for _, instances := range frequencies {
		markAntinodes(instances, antennas)
	}
	ans := 0
	for _, row := range antennas {
		for _, antenna := range row {
			if antenna == '#' {
				ans++;
			}
		}
	}
	fmt.Println(ans)
}
