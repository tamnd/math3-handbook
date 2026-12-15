---
title: Từ giấy sang Lean
source: content/F1-proofs/12-lean-proofs/04-paper-to-lean.md
source_hash: "b2dec4ba"
translator: agent
reviewed_by: ""
---

Mỗi chương 1, 2, 3, 5, 7, 10 và 11 đã làm một chứng minh trong Lean. Mục này ghép các mảnh lại với nhau. Nó liệt kê các tactic mà một chứng minh ngắn cần đến, và cho thấy mỗi bước của một chứng minh trên giấy trở thành một tactic như thế nào.

::: definition def:tactic (Tactic) {lean="none: a tactic is not a declaration"}
Một **tactic** là một lệnh trong một chứng minh Lean làm thay đổi mục tiêu. Nó đóng mục tiêu lại, hoặc thay mục tiêu bằng một hay nhiều mục tiêu mới dễ chứng minh hơn. Một chứng minh ở chế độ tactic là từ `by` theo sau là một danh sách các tactic, và chứng minh hoàn tất khi không còn mục tiêu nào.
:::

Một tactic không phải là một định lý, và Lean không giữ nó lại sau chứng minh. Nó chỉ xây dựng một biểu thức chứng minh, rồi Lean kiểm tra biểu thức đó. Vì thế hai danh sách tactic khác nhau có thể xây dựng cùng một chứng minh.

## Infoview

Khi bạn viết một chứng minh trong một trình soạn thảo có Lean, một bảng bên cạnh mã cho thấy ngữ cảnh và mục tiêu tại vị trí của con trỏ. Bảng này gọi là infoview. @fig:lean-infoview cho thấy nó tại ba điểm của một chứng minh. Hãy di chuyển con trỏ từng dòng một và mỗi lần đọc infoview. Đây là cách tốt nhất để đọc một chứng minh Lean, và cũng là cách tốt nhất để viết nó.

::: figure fig:lean-infoview {fig=f1-lean-infoview width=1.0}
Infoview tại ba điểm của chứng minh rằng $a \mid b$ và $b \mid c$ cho $a \mid c$. (a) Lúc bắt đầu: ba số, hai giả thiết và mục tiêu. (b) Sau `rcases` trên cả hai giả thiết: các nhân chứng $k$ và $l$ cùng hai phương trình. (c) Sau `use k * l`: mục tiêu là một phương trình, và `rw` cùng `ring` chứng minh nó.
:::

## Các tactic chính

Mỗi tactic trong bảng dưới đây thực hiện một bước của một chứng minh trên giấy. Cột giữa cho những lời của bước đó.

| Tactic | Trên giấy | Tác động lên mục tiêu |
| --- | --- | --- |
| `intro x h` | “Cho $x$ là ...; giả sử ...” | chuyển một $\forall$ hoặc giả thiết của một $\Rightarrow$ vào ngữ cảnh |
| `apply t` | “Theo định lý $t$, chỉ cần chứng minh ...” | thay mục tiêu bằng các giả thiết của $t$ |
| `exact e` | “Đây chính là $e$.” | đóng mục tiêu bằng chứng minh $e$ |
| `rw [h]` | “Đặt vế phải của $h$ vào chỗ của vế trái.” | viết lại mục tiêu bằng phương trình $h$ |
| `simp` | “Rút gọn, ta được ...” | dùng nhiều phương trình đã biết để rút gọn mục tiêu |
| `induction n with` | “Quy nạp trên $n$.” | tách mục tiêu thành bước cơ sở và bước quy nạp |
| `rcases h with ...` | “Gọi $k$ là số sao cho ...”, “Trong trường hợp thứ nhất ...” | tách một $\exists$, một $\wedge$ hoặc một $\vee$ trong một giả thiết |
| `use a` | “Lấy $a$.” | đưa ra nhân chứng cho một $\exists$ trong mục tiêu |
| `constructor` | “Ta chứng minh cả hai phần.” | tách một $\wedge$ hoặc một $\Leftrightarrow$ trong mục tiêu |
| `left`, `right` | “Ta chứng minh vế thứ nhất (thứ hai) của mệnh đề hoặc.” | chọn một vế của một $\vee$ trong mục tiêu |
| `omega` | “Theo số học.” | chứng minh các phương trình và bất phương trình tuyến tính trên $\mathbb{N}$ và $\mathbb{Z}$ |
| `decide` | “Kiểm tra mọi trường hợp.” | tính giá trị chân lý của một mệnh đề có hữu hạn trường hợp |

Các tactic `ring`, `norm_num` và `by_contra` của các chương trước vẫn tiếp tục được dùng. Tactic `ring` chứng minh các phương trình bằng các quy tắc của đại số, `norm_num` chứng minh các sự kiện về những số cụ thể, và `by_contra h` mở đầu một chứng minh bằng phản chứng.

@fig:tactic-goals cho thấy ba trong số các tactic này thay đổi mục tiêu như thế nào. Tactic `intro` chuyển một phần của mục tiêu vào ngữ cảnh. Tactic `apply` đi ngược, từ mục tiêu đến các mục tiêu mới. Tactic `rcases` đi xuôi, từ một giả thiết đến các giả thiết mới.

::: figure fig:tactic-goals {fig=f1-tactic-goals width=1.0}
Ba tactic thay đổi ngữ cảnh (phía trên vạch) và mục tiêu (phía dưới vạch) như thế nào. (a) `intro` chuyển giả thiết của một phép kéo theo vào ngữ cảnh. (b) `apply` thay mục tiêu bằng các giả thiết của một định lý. (c) `rcases` thay một giả thiết có “hoặc” bằng hai trường hợp, mỗi trường hợp có mục tiêu riêng.
:::

## Bốn bản dịch sang Lean

Mỗi ví dụ dưới đây bắt đầu từ một chứng minh trên giấy và đưa ra chứng minh Lean với cùng các bước.

::: example ex:lp-set-distributive (Tập hợp)
*Khẳng định.* $A \cap (B \cup C) \subseteq (A \cap B) \cup (A \cap C)$.

*Chứng minh.* Cho $x \in A \cap (B \cup C)$. Khi đó $x \in A$, và $x \in B$ hoặc $x \in C$. Nếu $x \in B$ thì $x \in A \cap B$. Nếu $x \in C$ thì $x \in A \cap C$. Trong cả hai trường hợp, $x$ thuộc hợp.

```lean
example {α : Type} (A B C : Set α) :
    A ∩ (B ∪ C) ⊆ (A ∩ B) ∪ (A ∩ C) := by
  intro x hx
  rcases hx with ⟨hA, hB | hC⟩
  · left
    exact ⟨hA, hB⟩
  · right
    exact ⟨hA, hC⟩
```

Dòng đầu là “Cho $x \in A \cap (B \cup C)$”. Mẫu `⟨hA, hB | hC⟩` tách “và” rồi tách “hoặc” trong một bước, nên dòng thứ hai là “Khi đó $x \in A$, và $x \in B$ hoặc $x \in C$”. Hai dấu chấm là hai trường hợp. Trong mỗi trường hợp, `left` hoặc `right` chọn vế của hợp, và `exact` đưa ra hai sự kiện của giao.
:::

::: example ex:lp-dvd-trans (Quan hệ chia hết)
*Khẳng định.* Nếu $a \mid b$ và $b \mid c$ thì $a \mid c$. Đây là phần 2 của @prop:divides-rules.

*Chứng minh.* Đặt $b = ak$ và $c = bl$. Khi đó $c = (ak)l = a(kl)$, nên $a \mid c$ với nhân chứng $kl$.

```lean
theorem dvd_trans' (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  rcases h1 with ⟨k, hk⟩
  rcases h2 with ⟨l, hl⟩
  use k * l
  rw [hl, hk]
  ring
```

Trong Lean, `a ∣ b` có nghĩa là có một `k` với `b = a * k`. Vậy `rcases` cho `hk : b = a * k` và `hl : c = b * l`. Sau `use k * l`, mục tiêu là `c = a * (k * l)`. Các phép viết lại đặt `b * l` vào chỗ của `c` rồi đặt `a * k` vào chỗ của `b`, và `ring` chứng minh `a * k * l = a * (k * l)`. Ký hiệu `∣` được gõ là `\mid`, và nó không phải là thanh dọc `|` trên bàn phím. Tên kết thúc bằng một dấu phẩy trên, vì Mathlib đã có `dvd_trans`.
:::

::: example ex:lp-two-pow (Quy nạp)
*Khẳng định.* $n + 1 \leq 2^n$ với mỗi số tự nhiên $n$.

*Chứng minh.* Quy nạp trên $n$. Với $n = 0$: $1 \leq 1$. Bước quy nạp: giả sử $k + 1 \leq 2^k$. Khi đó $2^{k+1} = 2^k \cdot 2 \geq 2(k + 1) \geq k + 2$.

```lean
theorem two_pow_ge (n : ℕ) : n + 1 ≤ 2 ^ n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    omega
```

Phép viết lại `pow_succ` biến $2^{k+1}$ thành $2^k \cdot 2$. Sau đó `omega` làm phần còn lại của bước quy nạp. Nó coi $2^k$ là một số chưa biết $t$, và chứng minh $k + 2 \leq t \cdot 2$ từ $k + 1 \leq t$. Chứng minh trên giấy dùng cùng sự kiện đó.
:::

::: example ex:lp-decide (Kiểm tra hữu hạn)
Một số khẳng định nói về hữu hạn trường hợp, và Lean có thể kiểm tra từng trường hợp bằng cách tính.

```lean
example : 2 ∣ 10 ∧ 3 ∣ 12 := by
  constructor
  · decide
  · decide

example : ∀ n < 20, n * n % 4 = 0 ∨ n * n % 4 = 1 := by
  decide

example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by
  omega
```

Ví dụ thứ nhất tách “và” bằng `constructor`, và `decide` kiểm tra từng phần. Ví dụ thứ hai kiểm tra 20 trường hợp. Nó không chứng minh khẳng định cho mọi $n$; điều đó cần thuật toán chia và bốn trường hợp, như ở @thm:division-algorithm. Ví dụ thứ ba nói về mọi $n$, và `omega` chứng minh nó, vì đây là một sự kiện của số học tuyến tính có số dư.
:::

## Viết một chứng minh Lean

Để viết một chứng minh Lean, trước hết hãy viết chứng minh trên giấy. Sau đó đi từng bước:

1. Viết mệnh đề, và kết thúc nó bằng `:= by sorry`. Từ `sorry` đứng thay cho một chứng minh còn thiếu. Lean chấp nhận tệp kèm một cảnh báo, nhờ đó bạn biết rằng mệnh đề là mã Lean đúng.
2. Đặt tactic đầu tiên trước `sorry`, và đọc mục tiêu mới trong infoview.
3. Lặp lại cho đến khi mục tiêu được đóng, rồi xóa `sorry`.

Khi một tactic thất bại, Lean gạch dưới nó bằng màu đỏ và đưa ra một thông báo. Thông báo hay gặp nhất là “type mismatch”, khi `exact` được cho một chứng minh của một mệnh đề khác. Một thông báo khác là “did not find instance of the pattern”, khi `rw` không tìm thấy gì để viết lại. Trong cả hai trường hợp, hãy đọc lại mục tiêu: nó thường không phải là mục tiêu mà bạn nghĩ đến.

::: check chk:lp-lean
1. Trong @ex:lp-set-distributive, mục tiêu là gì sau dòng `left`?
2. Trong @ex:lp-dvd-trans, thứ tự `rw [hk, hl]` thất bại. Vì sao?
3. Tactic nào trong bảng của mục này thực hiện bước “Lấy $x = 3$” của một chứng minh trên giấy?
:::
