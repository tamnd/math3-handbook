---
title: "Tính toán"
source: content/F8-model-theory/04-quantifier-elimination/09-qelm-computing.md
source_hash: "ca3c24fa"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:qelm-presburger đã là một chương trình. Mục này viết chương trình ấy ra, chạy bằng tay và bằng Go, rồi hỏi chương trình chạy mất bao lâu.

## Tổng của các số 3 và các số 5

::: example ex:qelm-combinations (Tem thư 3 và 5)
Những số $c$ nào có dạng $3x + 5y$ với các số nguyên $x, y \geq 0$? Ta khử cả hai lượng từ khỏi
$$ \exists y \, \exists x \, (0 \leq x \wedge 0 \leq y \wedge 3x + 5y = c) . $$
Với $y$ cố định, số $x = (c - 5y) / 3$ phải là một số nguyên không âm. Vậy việc khử $\exists x$ cho ta $0 \leq y \wedge 5y \leq c \wedge D_3(c - 5y)$. Vì $c - 5y$ và $c + y$ có hiệu là $6y$, phần cuối cùng tương đương với $D_3(c + y)$. Bây giờ $y$ có một cận dưới, $-1 < y$, và một ước, $3$. Nếu có một nghiệm $y$, thì có một nghiệm trong số $0, 1, 2$, như trong @lem:qelm-test-points. Kết quả là
$$ \bigl( 0 \leq c \wedge D_3(c) \bigr) \vee \bigl( 5 \leq c \wedge D_3(c + 1) \bigr) \vee \bigl( 10 \leq c \wedge D_3(c + 2) \bigr) . $$
Ba phần ứng với các số dư $0$, $2$ và $1$ của $c$ theo môđun $3$. Vậy mọi $c \geq 0$ đều có dạng này, trừ $2$ và trừ $1$, $4$ và $7$.
:::

## Thuật toán

::: algorithm alg:qelm-cooper (Phép khử một lượng từ của Cooper)
Đầu vào: một biến $x$ và một công thức $\varphi$ không có lượng từ của $\mathcal{L}_{\mathbb{Z}}$. Đầu ra: một công thức không có lượng từ, tương đương với $\exists x \, \varphi$ modulo $T_{\mathbb{Z}}$.

1. Chuyển các phủ định vào trong và bỏ chúng đi, trừ các phủ định đứng trước $D_m$. Thay $=$ và $\neq$ bằng các bất đẳng thức.
2. Gọi $l$ là bội chung nhỏ nhất của các hệ số của $x$. Nhân mỗi công thức nguyên tử có $x$ sao cho $x$ có hệ số $l$. Viết $x$ thay cho $lx$, và thêm $\wedge \, D_l(x)$.
3. Gọi $\Delta$ là bội chung nhỏ nhất của tất cả các $m$ trong các phần $D_m(x + t)$ và $\neg D_m(x + t)$. Gọi $B$ là tập các hạng thức $t$ trong các phần $t < x$. Lập $\varphi_{-\infty}$.
4. Với $r = 1, \dots, \Delta$, viết ra $\varphi_{-\infty}(r)$, và $\varphi(t + r)$ với mỗi $t \in B$.
5. Trả về tuyển của $\Delta \cdot (1 + \lvert B \rvert)$ công thức này.
:::

Kết quả là đúng: các bước 1 và 2 cho ta một công thức tương đương, theo chứng minh của @thm:qelm-presburger, và các bước 3 đến 5 là @lem:qelm-test-points. Công thức không cần là một tuyển của các hội, vì bổ đề cho phép mọi công thức được dựng bằng $\wedge$ và $\vee$. Nhờ vậy ta tránh được một bước có thể làm cho công thức dài hơn nhiều.

Trong @fig:qelm-cooper, tám điểm thử thay mặt cho vô hạn số nguyên.

::: figure fig:qelm-cooper {fig=f8-qelm-cooper width=0.95}
Các điểm thử cho $\bigl( (2 < x \wedge x < 6) \vee 9 < x \bigr) \wedge D_4(x)$. Ở đây $\Delta = 4$ và $B = \{2, 9\}$. Công thức cho phép những $x$ nằm trong các đoạn vẽ đậm và là bội của $4$. Thuật toán thử bốn số nguyên sau $2$ và bốn số nguyên sau $9$, và tìm được $4$ và $12$. Hình vẽ không cho thấy bốn phép thử của $\varphi_{-\infty}$, ở đây là $\bot$. Đoạn bên phải kéo dài vô tận.
:::

Trong gói `presburger`, một công thức chỉ có các phần nguyên tử $0 < s$ và $D_m(s)$, cùng với phủ định của loại thứ hai. Hàm `Normal` thực hiện bước 2, hàm `Points` tìm $\Delta$ và $B$, và hàm `Far` lập $\varphi_{-\infty}$. Phần còn lại ngắn gọn.

```go file=examples/F8/presburger/qelm_cooper.go region=cooper
f = Normal(x, f)
delta, lower := Points(x, f)
far := Far(x, f)
var parts []Formula
for r := int64(1); r <= delta; r++ {
    parts = append(parts, far.Sub(x, Num(r)))
    for _, b := range lower {
        parts = append(parts, f.Sub(x, b.Plus(Num(r))))
    }
}
return Any(parts...)
```

Với một câu, hãy bắt đầu từ lượng từ trong cùng và viết $\forall x$ thành $\neg \exists x \, \neg$. Cuối cùng không còn biến nào, và ta tính được chân trị. Chương trình xác nhận rằng $1, 2, 4, 7$ là những số $c \geq 0$ duy nhất còn thiếu trong @ex:qelm-combinations. Chương trình quyết định câu nói điều này cho mọi $c$, nên đây không chỉ là một phép thử trên nhiều trường hợp.

## Thời gian

Một lượng từ cần $\Delta \cdot (1 + \lvert B \rvert)$ bản sao của công thức, và $\Delta$ có thể lớn. Công thức gồm các phần $y_i < p_i x$ ứng với $n$ số nguyên tố đầu tiên $p_i$ có $\Delta = p_1 \cdots p_n \geq 2^n$ (@exr:qelm-steps). Lượng từ tiếp theo bắt đầu với công thức dài hơn này. Một chương trình tốt hơn có thể tiết kiệm thời gian, nhưng có một giới hạn cho mọi chương trình. Fischer và Rabin chứng minh điều đó cho các số tự nhiên chỉ với $+$ và $=$.

::: theorem thm:qelm-fischer-rabin (Fischer và Rabin, phát biểu)
Có một hằng số $c > 0$ với tính chất sau. Lấy một thuật toán bất kỳ quyết định những câu nào đúng trong $(\mathbb{N}, +)$. Khi đó có một $n_0$, và với mỗi $n > n_0$ có một câu độ dài $n$ mà thuật toán cần hơn $2^{2^{cn}}$ bước.
:::

Chứng minh nằm trong [@fischer1974], và không chứng minh nào của cuốn sách này dùng định lý ấy. Một thuật toán như vậy tồn tại theo @cor:qelm-pr-complete. Các tác giả nhận xét rằng cận này cũng đúng cho các thuật toán không đơn định. Với $(\mathbb{R}, +)$, họ chứng minh cận $2^{cn}$. Vậy một lý thuyết có thể quyết định được mà vẫn nằm ngoài tầm với đối với các câu dài. Với các câu có $+$ và $\cdot$ đúng trong $\mathbb{N}$, không có thuật toán nào cả (@cor:inc-church).

::: check chk:qelm-computing

1. Áp dụng thuật toán cho $\exists x \, (y < 2x \wedge 2x < z)$. Các giá trị $l$, $\Delta$ và $B$ là gì, và kết quả là gì?
2. Nêu một công thức mà với công thức ấy ta cần $\varphi_{-\infty}$, vì $B$ rỗng.
3. Thuật toán có thể dùng các cận trên thay cho các cận dưới không?
:::
