---
title: "Hạ theo tọa độ"
source: content/C5-data-analysis/04-ridge-lasso/04-rgl-coordinate.md
source_hash: "86027d1b"
translator: agent
reviewed_by: ""
---

C4 đã giải lasso bằng phương pháp gradient gần kề (@alg:prox-ista), và đã cực tiểu hóa các hàm bậc hai theo từng tọa độ một (@alg:gdes-coordinate). Với lasso, giá trị nhỏ nhất dọc theo một tọa độ có công thức tường minh, đó là ngưỡng mềm. Đi vòng qua các tọa độ là cách chuẩn để khớp lasso [@friedman2010].

## Một tọa độ

::: proposition prop:rgl-coordinate-update (Bước cập nhật theo tọa độ)
Cố định mọi hệ số trừ $b_j$, và cho $r_j = y - \sum_{k \ne j} x_k b_k$ là phần dư khi bỏ số hạng của $b_j$. Xem như một hàm của $b_j$, hàm mục tiêu @eq:rgl-lasso có điểm cực tiểu duy nhất
$$ b_j = \frac{S_\lambda\big( x_j^{\mathsf T} r_j / n \big)}{\lVert x_j \rVert^2 / n} . $$ {#eq:rgl-cd-update}
Với các cột chuẩn hóa, mẫu số bằng 1.
:::

::: proof
Đặt $a = \lVert x_j \rVert^2 / n > 0$ và $c = x_j^{\mathsf T} r_j / n$. Vì $y - Xb = r_j - x_j b_j$, hàm mục tiêu, xem như một hàm của $s = b_j$, là
$$ \frac{1}{2n} \lVert r_j - x_j s \rVert^2 + \lambda \lvert s \rvert + C = a \Big( \frac12 \big( s - \tfrac{c}{a} \big)^2 + \frac{\lambda}{a} \lvert s \rvert \Big) + C' , $$
trong đó $C$ và $C'$ không phụ thuộc vào $s$. Theo @prop:prox-soft-thresholding, biểu thức trong ngoặc có điểm cực tiểu duy nhất $S_{\lambda/a}(c/a)$. Từ @eq:prox-soft, $S_{\lambda/a}(c/a) = S_\lambda(c)/a$ với $a > 0$.
:::

::: lean prop:rgl-coordinate-update
:::

Bước cập nhật cần $x_j^{\mathsf T} r_j$. Hãy luôn cập nhật phần dư đầy đủ $r = y - Xb$. Khi đó $x_j^{\mathsf T} r_j = x_j^{\mathsf T} r + \lVert x_j \rVert^2 b_j$, và khi $b_j$ thay đổi một lượng $\delta$ thì $r$ thay đổi một lượng $-\delta x_j$. Mỗi bước cập nhật tốn $O(n)$ phép tính, và một lượt quét qua mọi tọa độ tốn $O(np)$, bằng một bước gradient.

::: algorithm alg:rgl-lasso-cd (Hạ theo tọa độ cho lasso)
Đầu vào: ma trận $X$ cỡ $n \times p$, biến đáp ứng $y$, trọng số $\lambda > 0$, một điểm xuất phát $b$ và một dung sai $\varepsilon$.
1. $r \leftarrow y - Xb$ và $a_j \leftarrow \lVert x_j \rVert^2 / n$ với mỗi $j$
2. lặp lại cho đến khi một lượt quét kết thúc với $m \le \varepsilon$:
3. | $m \leftarrow 0$
4. | với $j = 1, \dots, p$:
5. | | $z \leftarrow x_j^{\mathsf T} r / n + a_j b_j$ và $\delta \leftarrow S_\lambda(z)/a_j - b_j$
6. | | $r \leftarrow r - \delta x_j$, $b_j \leftarrow b_j + \delta$ và $m \leftarrow \max(m, \lvert \delta \rvert)$
7. trả về $b$
:::

Phương thức `CD` của `examples/C5/shrink/cd.go` chạy thuật toán này. Bước bên trong của nó là:

```go file=examples/C5/shrink/cd.go region=lasso-cd
old := b[j]
z := dot(x, r)/n + q.Sq[j]*old // x_j^T r_j / n, with r_j the residual without the term of b_j
b[j] = Soft(z, lam) / q.Sq[j]  // the minimum of the objective along the coordinate j
if d := b[j] - old; d != 0 {
    for i := range r {
        r[i] -= x[i] * d // keep r = y - X b
    }
}
```

Mỗi bước cập nhật chỉ có thể làm giảm $F$. Phương pháp hội tụ vì phần không trơn $\lambda \lVert b \rVert_1$ là tổng của các hàm, mỗi hàm chỉ theo một tọa độ. P. Tseng đã chứng minh rằng với một hàm lồi có dạng một hàm trơn cộng một tổng như vậy, mọi điểm giới hạn của phương pháp hạ theo tọa độ tuần hoàn đều là điểm cực tiểu [@tseng2001]. Nếu $X$ có hạng $p$, điểm cực tiểu là duy nhất và các điểm lặp hội tụ tới nó. Với một số hạng phạt ràng buộc các tọa độ với nhau, chẳng hạn $\lvert b_1 - b_2 \rvert$, phương pháp hạ theo tọa độ có thể dừng tại một điểm không phải là điểm cực tiểu.

## Tốc độ trên dữ liệu rượu vang

@fig:rgl-coordinate so sánh các phương pháp trên các mẫu rượu vang. Sai số là $F(b_k) - F^*$ sau $k$ lượt quét, xuất phát từ $b_0 = 0$. Phương pháp gradient gần kề dùng bước $1/L$, trong đó $L = 3.09$ là trị riêng lớn nhất của $X^{\mathsf T} X / n$. Trị riêng nhỏ nhất là 0.060.

::: figure fig:rgl-coordinate {fig=c5-rgl-coordinate width=0.85}
Sai số $F(b_k) - F^*$ của lasso trên các mẫu rượu vang huấn luyện sau $k$ lượt quét từ $b_0 = 0$, trên thang lôgarit. Hạ theo tọa độ với $\lambda = 0.03$ (nét liền) và $\lambda = 0.003$ (nét đứt), và phương pháp gradient gần kề với $\lambda = 0.003$ và bước $1/L$ (nét chấm).
:::

Với $\lambda = 0.03$, phương pháp hạ theo tọa độ có sai số dưới $10^{-11}$ sau 14 lượt quét. Với $\lambda = 0.003$ nó chậm hơn: nhiều hệ số khác không hơn, trong đó có cặp tương quan độ axit cố định và khối lượng riêng, và một bước chính xác theo một biến trong cặp làm mất đi một phần bước theo biến kia. Sai số là $1.2 \cdot 10^{-9}$ sau 30 lượt quét và dưới $10^{-11}$ sau 37 lượt. Phương pháp gradient gần kề, với cùng chi phí cho mỗi bước, vẫn có sai số trên $10^{-4}$ sau 40 bước.

## Khởi động ấm

Ta hiếm khi chỉ muốn một trọng số. Đường đi là một danh sách các trọng số từ $\lambda_{\max}$, trọng số nhỏ nhất có nghiệm bằng 0 (@sec:rgl-path), xuống tới $\lambda_{\max}/1000$, gồm 100 trọng số cách đều nhau trên thang lôgarit. Mỗi lần giải bắt đầu từ nghiệm của trọng số trước đó, như trong @alg:prox-lasso-path. Các trọng số gần nhau có nghiệm gần nhau, nên mỗi lần giải chỉ cần ít lượt quét. Phương thức `Path` của `cd.go` làm việc này với dung sai $10^{-12}$, và tại mỗi trọng số trong 100 trọng số, kết quả của nó thỏa @eq:rgl-kkt với sai số không quá $10^{-8}$.

::: check chk:rgl-coordinate
1. Với các cột chuẩn hóa, $b = 0$ và $\lambda = 0.1$, bước cập nhật đầu tiên của một cột có $x_j^{\mathsf T} y / n = 0.3$ là gì?
2. Vì sao bước cập nhật cộng $a_j b_j$ vào $x_j^{\mathsf T} r / n$?
3. Vì sao khởi động ấm giúp ích nhiều hơn với một lưới trọng số mịn so với một lưới thô?
:::
