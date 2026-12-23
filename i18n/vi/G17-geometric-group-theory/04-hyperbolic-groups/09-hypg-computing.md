---
title: "Tính bằng chương trình"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/09-hypg-computing.md
source_hash: "96758c0e"
translator: agent
reviewed_by: ""
---

Hàm sau đây chạy @alg:hypg-dehn-algorithm với hai ngăn xếp của Mục 4.4 và một từ quan hệ $r$. Một chữ cái viết hoa thay cho một nghịch đảo. Bảng tra là từ $rr$ và nghịch đảo của nó.

```go file=examples/G17/hyperbolic/dehn.go region=dehn
// Dehn shortens the word w with the relator r and counts the replacements. It replaces a part u with at least run
// letters if uv is a cyclic conjugate of r or of its inverse. The inverse of the letter s is s^0x20.
func Dehn(w, r string, run int) (string, int) {
    table := r + r + "|" + Inverse(r+r)
    left, right := []byte{}, []byte{} // the tops of both stacks are at the end
    for i := len(w) - 1; i >= 0; i-- {
        right = append(right, w[i])
    }
    count := 0
    for len(right) > 0 {
        s := right[len(right)-1]
        right = right[:len(right)-1]
        if n := len(left); n > 0 && left[n-1] == s^0x20 {
            left = left[:n-1]
            continue
        }
        left = append(left, s)
        for k := min(len(r), len(left)); k >= run; k-- {
            cut := len(left) - k
            i := strings.Index(table, string(left[cut:]))
            if i < 0 {
                continue
            }
            for _, x := range []byte(table[i+k : i+len(r)]) {
                right = append(right, x^0x20)
            }
            left = left[:cut]
            count++
            break
        }
    }
    return string(left), count
}
```

Với nhóm mặt, từ quan hệ $r$ là `abABcdCD`, và `run` là $5$. Một phép thử tạo $1000$ tích ngẫu nhiên của các liên hợp của $r$ và $r^{-1}$, và mỗi tích trở thành từ rỗng. Theo @lem:hypg-surface-dehn, điều này đúng cả với `run` $= 6$, và phép thử xác nhận điều đó.

::: algorithm alg:hypg-four-points (Hằng số của điều kiện bốn điểm)
Đầu vào: các khoảng cách giữa các điểm của một không gian mêtric hữu hạn. Đầu ra: số $\eta$ nhỏ nhất trong @eq:hypg-four-sums.

1. Với mỗi tập bốn điểm, tính ba tổng khoảng cách ứng với ba cách chia thành hai cặp.
2. Lấy tổng lớn nhất trừ đi tổng lớn thứ hai.
3. Trả về một nửa của hiệu lớn nhất tìm được trong bước 2.
:::

```go file=examples/G17/hyperbolic/fourpoints.go region=fourpoints
// FourPoints returns the least constant in the condition with four points for the distance table d.
func FourPoints(d [][]int) float64 {
    worst := 0
    for x := range d {
        for y := range x {
            for z := range y {
                for t := range z {
                    a, b, c := d[x][y]+d[z][t], d[x][z]+d[y][t], d[x][t]+d[y][z]
                    a, b = max(a, b), min(a, b)
                    a, b = max(a, c), max(b, min(a, c))
                    worst = max(worst, a-b)
                }
            }
        }
    }
    return float64(worst) / 2
}
```

Thời gian chạy tăng như lũy thừa bậc bốn của số điểm. Sau đây là một số giá trị:

| Không gian | Số điểm | $\eta$ nhỏ nhất |
| --- | --- | --- |
| một cây ngẫu nhiên | $40$ | $0$ |
| lưới gồm $n \times n$ điểm, $n = 2, \dots, 7$ | $n^2$ | $n - 1$ |
| một chu trình có $12$ cạnh và một chu trình có $24$ cạnh | $12$, $24$ | $3$, $6$ |
| các hình cầu $B(1)$ và $B(2)$ trong nhóm hình tám cạnh | $9$, $65$ | $0$, $0$ |
| hình cầu $B(3)$ trong nhóm hình tám cạnh | $457$ | $2$ |

Nhóm hình tám cạnh là nhóm $\Gamma$ của @thm:qiso-octagon với tám phép ghép cặp các cạnh $t_k$ làm phần tử sinh. Với các lưới, hằng số tăng theo đường kính, và điều đó phải xảy ra theo @ex:hypg-lattice. Một phần hữu hạn của một nhóm chỉ cho một cận dưới của số $\eta$ của cả nhóm. Các từ quan hệ có $8$ chữ cái, nên $B(2)$ vẫn có các khoảng cách của một cây, còn $B(3)$ thì không.

::: check chk:hypg-computing
1. Chương trình kiểm tra bao nhiêu tập bốn điểm với $65$ điểm của $B(2)$?
2. Chương trình trả về $\eta = 1$ với lưới gồm $2 \times 2$ điểm. Bốn điểm nào cho giá trị này?
3. Hàm `Dehn` trả về gì với từ `acAC` và `run` $= 5$? Điều này nói gì về $a$ và $c$?
:::
