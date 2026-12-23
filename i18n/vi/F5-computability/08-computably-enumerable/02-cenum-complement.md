---
title: Một tập và phần bù của nó
source: content/F5-computability/08-computably-enumerable/02-cenum-complement.md
source_hash: "e2730932"
translator: agent
reviewed_by: ""
---

Một chương trình cho một tập c.e. $A$ nói “có” trong thời gian hữu hạn trên các phần tử của $A$ và im lặng trên các số khác. Nếu một chương trình thứ hai nói “có” trên các phần tử của phần bù $\overline{A} = \mathbb{N} \setminus A$, thì hai chương trình cùng nhau quyết định được $A$. Post lấy nhận xét này làm điểm khởi đầu của lý thuyết các tập c.e. [@post1944].

Một tập có phần bù là c.e. là một **tập đối c.e.**.

::: theorem thm:cenum-complement (Định lý phần bù)
Một tập $A \subseteq \mathbb{N}$ quyết định được khi và chỉ khi $A$ và $\overline{A}$ đều là c.e. Vậy các tập quyết định được là các tập vừa c.e. vừa đối c.e.
:::

::: lean thm:cenum-complement
:::

::: algorithm alg:cenum-decide (Quyết định từ hai bộ liệt kê)
1. đầu vào: $x$, và các chương trình $P_a$ và $P_b$ với $W_a = A$ và $W_b = \overline{A}$
2. với $s = 0, 1, 2, \dots$:
3. nếu lần chạy $P_a$ trên $x$ dừng trong vòng $s$ bước thì trả về $1$
4. nếu lần chạy $P_b$ trên $x$ dừng trong vòng $s$ bước thì trả về $0$
:::

::: proof (của @thm:cenum-complement)
Nếu $A$ quyết định được thì $\overline{A}$ cũng vậy, và các tập quyết định được là c.e. Ngược lại, cho $W_a = A$ và $W_b = \overline{A}$. Mỗi $x$ thuộc đúng một trong hai tập $A$ và $\overline{A}$, nên đúng một trong hai lần chạy trên $x$ dừng, sau một số $t$ bước nào đó. @alg:cenum-decide trả về tại giai đoạn $s = t$, với $1$ nếu $x \in A$ và $0$ nếu không. Vậy nó tính $\chi_A$.
:::

Hàm Go `Decide` nhận hai bộ liệt kê, mỗi bộ là một hàm cho các phần tử tìm được tại một giai đoạn. Nó chờ cho đến khi $x$ xuất hiện trong một trong hai danh sách.

```go file=examples/F5/ce/ce.go region=decide
for s := 0; s <= maxStage; s++ {
    if slices.Contains(in(s), x) {
        return true, s, true
    }
    if slices.Contains(out(s), x) {
        return false, s, true
    }
}
return false, maxStage, false
```

@fig:cenum-two-listers chạy nó trên các số chẵn. Bộ liệt kê của HaltsIfEven ở Chương 1 liệt kê $2i$ tại giai đoạn $5i + 1$. Bản đối xứng của nó, HaltsIfOdd, được định nghĩa trong `examples/F5/ce`, liệt kê $2i + 1$ tại giai đoạn $5i + 3$. Các giai đoạn này không phải là các ngân sách bước $s$ của @alg:cenum-decide. Một bộ liệt kê Go liệt kê $x$ tại giai đoạn $x + t$ khi lần chạy trên $x$ dừng sau $t$ bước, để mỗi giai đoạn chỉ có hữu hạn lần chạy cần thử. Phép kiểm thử `TestDecide` kiểm tra câu trả lời và giai đoạn với mỗi $x < 30$.

::: figure fig:cenum-two-listers {fig=f5-cenum-two-listers width=1.0}
Quyết định tập các số chẵn từ hai bộ liệt kê. Hàng trên: bộ liệt kê của HaltsIfEven; hàng dưới: bộ liệt kê của HaltsIfOdd; mỗi dấu là một số được liệt kê tại giai đoạn của nó, từ $0$ đến $20$. Bộ quyết định được hỏi về $7$ chờ cho đến khi $7$ xuất hiện trong một trong hai danh sách, tại giai đoạn $18$ ở danh sách dưới, và trả lời “lẻ”.
:::

Tập dừng là tập đầu tiên vừa c.e. vừa không quyết định được.

::: proposition prop:cenum-k-ce ($K$ là c.e. và không đối c.e.)
$K$ và $K_0$ là c.e. và không quyết định được. Vậy $\overline{K}$ và $\overline{K_0}$ không là c.e.
:::

::: proof
$K$ là miền xác định của $e \mapsto \Phi(e, e)$, và $K_0$ là miền xác định của $z \mapsto \Phi(\pi_1(z), \pi_2(z))$. Cả hai hàm đều tính được theo @thm:halt-universal. Không tập nào trong hai tập quyết định được, theo @thm:halt-halting và @prop:rice-k-k0. Nếu $\overline{K}$ là c.e., @thm:cenum-complement sẽ làm $K$ quyết định được, và điều tương tự đúng với $K_0$.
:::

::: lean prop:cenum-k-ce
:::

Sự kiện $\overline{K}$ không là c.e. có một chứng minh một dòng riêng. Nếu $\overline{K} = W_a$, thì $a \in W_a \iff a \in K \iff a \notin \overline{K} \iff a \notin W_a$. Trong Mathlib, `ComputablePred.halting_problem_re` nói rằng bài toán dừng là c.e., và `ComputablePred.halting_problem_not_re` nói rằng phủ định của nó không là c.e.

Vậy các tập c.e. không đóng với phép lấy phần bù. Không chương trình nào liệt kê các chương trình không bao giờ dừng trên chính số hiệu của mình, như Chương 6 đã báo trước. F2 đã cần sự kiện này trong @sec:inc-road: một tập quyết định được khi nó và phần bù của nó đều liệt kê được, và các chương trình dừng tạo thành một tập liệt kê được nhưng không quyết định được.

$K$ nằm ở đỉnh của các tập c.e. Mọi tập c.e. $A$ có $A \le_1 K$ (@exr:rice-k-complete). Cùng với @prop:cenum-union, điều này cho một mô tả bằng phép quy dẫn: một tập là c.e. khi và chỉ khi nó quy dẫn nhiều-một được về $K$.

::: check chk:cenum-complement
1. Phần bù của một tập quyết định được có là c.e. không?
2. Trên đầu vào $x$, @alg:cenum-decide cần bao nhiêu giai đoạn, tính theo hai lần chạy trên $x$?
3. Tập $\{ e : \varphi_e(e) \text{ is undefined} \}$ có là c.e. không?
:::
