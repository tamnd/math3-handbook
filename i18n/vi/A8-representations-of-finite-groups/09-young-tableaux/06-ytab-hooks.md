---
title: "Công thức độ dài móc"
source: content/A8-representations-of-finite-groups/09-young-tableaux/06-ytab-hooks.md
source_hash: "4bbac128"
translator: agent
reviewed_by: ""
---

Bậc $f^\lambda$ đếm các bảng chuẩn, và hệ thức truy hồi của @sec:symr-lattice tính nó theo từng tầng. Mục này đưa ra một công thức đóng, do Frame, Robinson và Thrall tìm ra, cùng với chứng minh xác suất của Greene, Nijenhuis và Wilf.

## Móc

Ta viết $(i, j)$ cho ô ở hàng $i$ và cột $j$ của một biểu đồ.

::: definition def:ytab-hook (Độ dài móc)
Cho $\lambda$ là một phân hoạch và $(i, j)$ là một ô của $\lambda$. Móc của $(i, j)$ là tập các ô $(i, j')$ với $j' \ge j$ và $(i', j)$ với $i' \ge i$. Ta gọi số ô trong móc là **độ dài móc** $h(i, j)$:
$$ h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1 . $$
:::

::: lean def:ytab-hook
:::

Hai số hạng đếm các ô bên phải $(i, j)$ và các ô bên dưới nó. Một ô có $h(i, j) = 1$ đúng khi nó là một góc. Phép đối xứng qua đường chéo gửi móc của $(i, j)$ trong $\lambda$ tới móc của $(j, i)$ trong $\lambda'$. @fig:ytab-hooks cho thấy các độ dài móc của $(4, 3, 2, 1)$.

::: figure fig:ytab-hooks {fig=a8-ytab-hooks width=0.95}
Các độ dài móc của $(4, 3, 2, 1)$, viết trong các ô. Các ô tô đậm tạo thành móc của $(1, 2)$, có độ dài $5$. Tích của mười độ dài móc là $4725$.
:::

## Bước đi trên móc

Đặt $F(\lambda) = n!/\prod h(i, j)$ với $\lambda \vdash n$, và $F(\emptyset) = 1$. Ta muốn chứng minh $F(\lambda) = f^\lambda$. Theo @sec:symr-lattice, $f^\lambda$ được xác định bởi $f^\emptyset = 1$ và hệ thức truy hồi $f^\lambda = \sum_c f^{\lambda - c}$ lấy trên các góc $c$ của $\lambda$, trong đó $\lambda - c$ là $\lambda$ bỏ đi $c$. Vậy chỉ cần chứng minh
$$ \sum_c \frac{F(\lambda - c)}{F(\lambda)} = 1 . $$ {#eq:ytab-hook-sum}
Greene, Nijenhuis và Wilf tìm ra lý do vì sao tổng các số này bằng $1$: chúng là xác suất của các điểm kết thúc của một bước ngẫu nhiên.

Bước đi trên móc của $\lambda$ chọn một ô của $\lambda$, mỗi ô với xác suất $1/n$. Chừng nào ô $(a, b)$ chưa là một góc, nó chuyển tới một trong $h(a, b) - 1$ ô khác trong móc của nó, mỗi ô với xác suất $1/(h(a, b) - 1)$. Mỗi bước đều đi sang phải hoặc xuống dưới, nên bước đi kết thúc tại một góc. @fig:ytab-hook-walk cho thấy một bước đi.

::: figure fig:ytab-hook-walk {fig=a8-ytab-hook-walk width=0.95}
Một bước đi trên móc của $(4, 3, 2, 1)$. Nó bắt đầu tại $(1, 1)$, đi dọc móc của $(1, 1)$ tới $(1, 3)$, rồi dọc móc của $(1, 3)$ tới góc $(2, 3)$. Xác suất của nó là $\frac{1}{10} \cdot \frac{1}{6} \cdot \frac{1}{2}$.
:::

::: theorem thm:ytab-hook-length (Công thức độ dài móc) {lean="none: Mathlib chưa có công thức độ dài móc, và chứng minh của nó dài nên được để lại cho một lượt sau"}
Với mọi phân hoạch $\lambda$ của $n$,
$$ f^\lambda = \frac{n!}{\prod_{(i, j) \in \lambda} h(i, j)} . $$ {#eq:ytab-hook-length}
:::

::: proof
Cố định một góc $c = (\alpha, \beta)$. Khi ta bỏ $c$, thừa số $n!$ trở thành $(n - 1)!$, độ dài móc $h(\alpha, \beta) = 1$ biến mất, và các độ dài móc ở hàng $\alpha$ và ở cột $\beta$ giảm đi $1$. Các độ dài móc khác giữ nguyên. Vậy
$$ \frac{F(\lambda - c)}{F(\lambda)} = \frac{1}{n}\prod_{i < \alpha}\Big(1 + \frac{1}{h(i, \beta) - 1}\Big)\prod_{j < \beta}\Big(1 + \frac{1}{h(\alpha, j) - 1}\Big) . $$ {#eq:ytab-hook-ratio}
Ta chứng minh rằng đây là xác suất để bước đi kết thúc tại $c$. Khi đó @eq:ytab-hook-sum đúng, vì bước đi luôn kết thúc tại một góc, và $F(\lambda) = f^\lambda$ theo quy nạp trên $n$.

Một bước đi tới $c$ đi qua một tập $A$ các hàng và một tập $B$ các cột, với $\max A = \alpha$ và $\max B = \beta$, và nó bắt đầu tại $(\min A, \min B)$. Gọi $p(A, B)$ là xác suất để bước đi bắt đầu tại $(a, b) = (\min A, \min B)$ đi qua các hàng $A$ và các cột $B$ và kết thúc tại $c$. Ta khẳng định
$$ p(A, B) = \prod_{i \in A, i \ne \alpha}\frac{1}{h(i, \beta) - 1}\prod_{j \in B, j \ne \beta}\frac{1}{h(\alpha, j) - 1} . $$
Ta quy nạp trên $|A| + |B|$. Nếu $A = \{\alpha\}$ và $B = \{\beta\}$, bước đi bắt đầu tại $c$ và dừng lại, và cả hai vế đều bằng $1$. Nếu không thì $(a, b) \ne c$, và bước đầu tiên đi tới hàng kế tiếp của $A$ trong cột $b$, hoặc tới cột kế tiếp của $B$ trong hàng $a$. Vậy
$$ p(A, B) = \frac{1}{h(a, b) - 1}\big(p(A \setminus \{a\}, B) + p(A, B \setminus \{b\})\big) , $$
trong đó một số hạng bị bỏ đi nếu $a = \alpha$, hoặc nếu $b = \beta$. Theo giả thiết quy nạp, số hạng thứ nhất trong ngoặc bằng $p(A, B)$ nhân với $h(a, \beta) - 1$, và số hạng thứ hai bằng $p(A, B)$ nhân với $h(\alpha, b) - 1$. Từ công thức của độ dài móc,
$$ h(a, \beta) + h(\alpha, b) = h(a, b) + h(\alpha, \beta) = h(a, b) + 1 . $$
Vậy biểu thức trong ngoặc bằng $p(A, B)\,(h(a, b) - 1)$, và khẳng định được chứng minh. Nếu một số hạng bị bỏ đi, phép đếm vẫn đúng như vậy, vì khi đó $h(a, \beta) - 1 = h(a, b) - 1$ hoặc $h(\alpha, b) - 1 = h(a, b) - 1$.

Bây giờ lấy tổng $\frac{1}{n}p(A, B)$ trên mọi $A \subseteq \{1, \dots, \alpha\}$ với $\alpha \in A$ và $B \subseteq \{1, \dots, \beta\}$ với $\beta \in B$. Khai triển các tích trong @eq:ytab-hook-ratio cho cùng tổng đó.
:::

Đây là **công thức độ dài móc**. Với $\lambda = (3, 2)$, các độ dài móc là $4, 3, 1$ và $2, 1$, nên $f^{(3, 2)} = 120/24 = 5$, chính là năm bảng của @fig:ytab-opening. Với $(4, 3, 2, 1)$, @fig:ytab-hooks cho $f^{(4, 3, 2, 1)} = 10!/4725 = 768$. Đây là $f^\lambda$ lớn nhất với $n = 10$. Công thức cũng cho thấy $f^{\lambda'} = f^\lambda$, vì các độ dài móc của $\lambda'$ chính là các độ dài móc của $\lambda$.

## Tính các bậc

::: algorithm alg:ytab-hook (Các bậc theo công thức độ dài móc)
Đầu vào: một phân hoạch $\lambda$ của $n$. Đầu ra: $f^\lambda$.

1. Với mỗi ô $(i, j)$, tính $h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1$.
2. Trả về $n!$ chia cho tích các $h(i, j)$.
:::

```go file=examples/A8/young/young.go region=hook
f := new(big.Int).MulRange(1, int64(size(lam)))
p := big.NewInt(1)
for _, row := range Hooks(lam) {
    for _, h := range row {
        p.Mul(p, big.NewInt(int64(h)))
    }
}
f.Quo(f, p)
```

Chương trình dùng số nguyên lớn, vì $n!$ tràn $64$ bit khi $n \ge 21$. Phép kiểm thử kiểm tra $f^{(3, 2)} = 5$, $f^{(4, 3, 2, 1)} = 768$, phép đếm của @alg:ytab-standard, và @prop:ytab-sum-squares với $n = 10$.

::: check chk:ytab-hooks
1. Hãy tìm các độ dài móc của $(2, 2, 1)$, và $f^{(2, 2, 1)}$.
2. Hãy dùng công thức để chứng minh $f^{(n - 1, 1)} = n - 1$.
3. Trong @fig:ytab-hook-walk, xác suất để một bước đi bắt đầu tại $(1, 1)$ chuyển trước tiên tới $(1, 3)$ là bao nhiêu?
:::
