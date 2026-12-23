---
title: "Tính các phần"
source: content/N16-ergodic-theory/10-ergodic-decomposition/09-edc-computing.md
source_hash: "9f5d5321"
translator: agent
reviewed_by: ""
---

Cho $X$ hữu hạn, và cho $T : X \to X$ bảo toàn một độ đo xác suất $\mu$. Theo định lý Poincaré (@thm:prc-poincare) mỗi điểm $x$ có trọng số dương quay lại chính nó. Vậy nó nằm trên một chu trình. Vì $\mu(\{Tx\}) \ge \mu(\{x\})$, mọi điểm của chu trình có cùng trọng số. Vậy các phần ergodic là các độ đo đều trên các chu trình, và một chương trình tìm ra chúng trong một lượt.

::: algorithm alg:edc-components (Các phần ergodic của một hệ hữu hạn)
*Đầu vào:* một ánh xạ $T$ của $\{0, \dots, n - 1\}$ và các trọng số $w$ mà $T$ bảo toàn. *Đầu ra:* phần của mỗi điểm có trọng số dương, và kích thước của các phần.

1. Chưa điểm nào có phần. Đi qua các điểm $x = 0, 1, \dots, n - 1$, và làm Bước 2 với mỗi $x$ có $w(x) > 0$ mà chưa có phần.
2. Mở một phần mới. Đi theo $x, Tx, T^2x, \dots$ và đặt mỗi điểm vào phần này, cho đến khi điểm tiếp theo đã có một phần. Điểm tiếp theo này là $x$.
:::

```go file=examples/N16/decomposition/decomposition.go region=components
// Components returns the ergodic parts of the map t of {0, ..., n-1} that
// keeps the weights w. part[x] is the number of the part of x, or -1 if
// w[x] = 0, and size[p] is the number of points of the part p.
func Components(t []int, w []float64) (part, size []int) {
    part = make([]int, len(t))
    for x := range part {
        part[x] = -1
    }
    for x := range t {
        if w[x] == 0 || part[x] >= 0 {
            continue
        }
        p := len(size)
        size = append(size, 0)
        for y := x; part[y] < 0; y = t[y] {
            part[y] = p
            size[p]++
        }
    }
    return part, size
}
```

::: example ex:edc-cat-five (Ánh xạ con mèo trên 25 điểm)
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ tác động trên các cặp modulo $5$. Đa thức đặc trưng $t^2 - 3t + 1$ là $(t + 1)^2$ modulo $5$. Vậy $A = -(I + M)$ với $M^2 = 0$, và $A^n = (-1)^n (I + nM)$. Phương trình $Mv = 0$ đúng với năm bội của $v = (1, 2)$. Trên các bội này $A = -1$, nên ta được điểm bất động $0$ và hai chu trình có độ dài $2$. Với $20$ điểm còn lại, $A^n v = v$ đòi hỏi $n$ chẵn và chia hết cho $5$. Chúng tạo thành hai chu trình có độ dài $10$ (@fig:edc-components). Vậy $\mu$ là trung bình của năm phần ergodic với các trọng số $\frac1{25}, \frac2{25}, \frac2{25}, \frac{10}{25}, \frac{10}{25}$.
:::

::: figure fig:edc-components {fig=n16-edc-components width=0.55}
Ánh xạ con mèo trên lưới $5 \times 5$. Các điểm có cùng dấu nằm trên cùng một chu trình. Các độ dài là $1, 2, 2, 10, 10$.
:::

Với một độ đo trên hình vuông ta có thể ước lượng. Cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất. Cắt hình vuông thành các dải đứng hẹp. Biểu đồ tần suất của các điểm trong dải của $x$ là một ước lượng của $\mu_x$. Nó có hai sai số. Nếu một dải có $n$ điểm, thì tỉ lệ các điểm trong một ô có xác suất $p$ có độ lệch chuẩn $\sqrt{p(1 - p) / n}$. Ngoài ra dải này trộn lẫn các độ đo $\mu_{x'}$ của mọi đường thẳng đứng của nó.

@fig:edc-histogram cho thấy điều này với $10^5$ điểm của mật độ $x + y$ trong @ex:edc-density, với mười dải và mười ô. Với mật độ này, phân phối trên một dải đúng bằng độ đo có điều kiện của đường giữa của dải, nên ta chỉ thấy sai số thứ nhất.

::: figure fig:edc-histogram {fig=n16-edc-histogram width=0.95 panels=2}
Các độ đo có điều kiện từ $10^5$ điểm của mật độ $x + y$, trong dải đầu tiên (trái) và dải cuối cùng (phải) trong mười dải. Các cột là các biểu đồ tần suất, và các đường là các mật độ chính xác của $\mu_x$ trên đường giữa của dải.
:::

::: check chk:edc-computing
1. Thuật toán trả về gì với ánh xạ $0 \mapsto 1$, $1 \mapsto 0$, $2 \mapsto 0$ có các trọng số $\frac12, \frac12, 0$?
2. Trong một dải có $10^4$ điểm, độ lệch chuẩn của tỉ lệ của một ô có xác suất $\frac1{10}$ là bao nhiêu?
3. Vì sao biểu đồ tần suất không dùng được cho $\mathcal{Y} = \mathcal{I}$ của một ánh xạ chưa biết, nếu ta chỉ biết các điểm của $\mu$?
:::
