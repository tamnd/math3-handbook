---
title: Bài tập
source: content/F7-type-theory/09-inductive-constructions/exercises.md
source_hash: "204cf49a"
translator: agent
reviewed_by: ""
---

::: exercise exr:cic-which-rule {level=1}
Trong môi trường của chương, hãy viết dẫn xuất của mỗi phán đoán theo @def:cic-judgement, và gọi tên quy tắc tại mỗi nút.

1. $\mathcal{E}; \cdot \vdash \mathrm{Nat.succ}\,\mathrm{Nat.zero} : \mathrm{Nat}$
2. $\mathcal{E}; \cdot \vdash \lambda x{:}\mathrm{Nat}.\,x : \mathrm{Nat} \to \mathrm{Nat}$
3. $\mathcal{E}; \cdot \vdash \Pi A{:}\mathrm{Prop}.\,A : \mathrm{Prop}$
:::

::: exercise exr:cic-delta-step {level=1}
Định nghĩa `double` là $\lambda (n : \mathrm{Nat}).\,\mathrm{Nat.add}\,n\,n$. Hãy viết bước δ của nó, và các bước biến $\mathrm{double}\,1$ thành dạng chuẩn tắc đầu yếu của nó. Sau đó đi tiếp các bước cho tới chữ số $2$, và so tên các bước với kết quả của `cic -conv 'double 1' -with 2`.
:::

::: exercise exr:cic-is-nested {level=1}
Với mỗi khai báo, hãy cho biết nó có lồng theo nghĩa của @def:cic-nested hay không, và nếu có thì nó có chấp nhận được hay không.

1. `inductive Tm | var : Nat → Tm | app : Tm → List Tm → Tm`
2. `inductive T | mk : (Nat → T) → T`
3. `inductive T | mk : List Nat → T → T`
4. `inductive T | mk : Option T → T`
5. `inductive T | mk : (List T → Nat) → T`
:::

::: exercise exr:cic-universe-check {level=1}
Hãy cho biết khai báo nào dưới đây thỏa điều kiện 5 của @def:cic-inductive.

1. `inductive Box : Type 1 | mk : Type → Box`
2. `inductive P : Prop | mk : Type → P`
3. `inductive S : Type | mk : (α : Type) → α → S`
4. `inductive Wrap (α : Type 1) : Type 1 | mk : α → Wrap α`
:::

::: exercise exr:cic-even-odd {level=2}
Hãy viết `Even` và `Odd` của @sec:cic-inductives thành một họ duy nhất `EO : Bool → Nat → Prop` với ba hàm tạo, như trong @prop:cic-mutual với chỉ số `n` được giữ lại. Định nghĩa `Even n` là `EO true n` và `Odd n` là `EO false n`, chứng minh `Even 2` bằng các hàm tạo, và viết kiểu của `EO.rec`. Phần nào của nó cho hai động cơ của `Even.rec` trong Lean?
:::

::: exercise exr:cic-rose-rec {level=2}
Với hàm đệ quy nguyên thủy `Rose.rec` mà @sec:cic-inductives in ra, hãy định nghĩa `size : Rose → Nat`, số nút, với cả hai động cơ bằng `fun _ => Nat`. Tính `size (Rose.node [Rose.node [], Rose.node []])` bằng các bước ι, và kiểm tra kết quả trong Lean bằng `rfl`.
:::

::: exercise exr:cic-four-reductions {level=2}
Hãy chứng minh bằng tay rằng
$$ \mathcal{E}; \cdot \vdash \mathrm{Eq.refl}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ} : \mathrm{Eq}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ}\,(\lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.add}\,x\,1), $$
và gọi tên mỗi bước của phép chuyển đổi. Nó dùng những loại nào trong bốn loại của @def:cic-judgement, và @alg:cic-defeq dùng chúng theo thứ tự nào?
:::

::: exercise exr:cic-guard-fail {level=2}
Hãy cho biết điểm bất động nào dưới đây thỏa điều kiện canh của @def:cic-guard. Với mỗi điểm bất động không thỏa, hãy chỉ ra lời gọi thất bại.

1. `fix half (n : nat) : nat := match n with O => O | S O => O | S (S k) => S (half k) end`
2. `fix f (n : nat) : nat := match n with O => O | S k => f (pred (S k)) end`
3. `fix g (n m : nat) {struct n} : nat := match n with O => m | S k => g k (S m) end`
4. `fix loop (n : nat) : nat := loop n`

Điểm bất động của mục 2 có dừng trên mọi đầu vào không?
:::

::: exercise exr:cic-imax {level=2}
Hãy tìm loại (sort) của mỗi kiểu theo quy tắc cho Π trong @def:cic-judgement.

1. $\Pi A{:}\mathrm{Type}.\,A \to A$
2. $\Pi P{:}\mathrm{Prop}.\,P \to P$
3. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Eq}\,\mathrm{Nat}\,n\,n$
4. $\mathrm{Nat} \to \mathrm{Prop}$
5. $\Pi \alpha{:}\mathrm{Type}\,1.\,\alpha \to \mathrm{Prop}$

Những đáp án nào thay đổi nếu thay $\mathrm{imax}$ bằng $\max$?
:::

::: exercise exr:cic-lazy-delta {level=2}
Hãy thêm định nghĩa $\mathrm{quad} := \lambda (n : \mathrm{Nat}).\,\mathrm{double}\,(\mathrm{double}\,n)$ vào môi trường của chương. Cho biết độ cao của `Nat.add`, `double` và `quad`. Lần theo @alg:cic-defeq trên $\mathrm{quad}\,1 \equiv \mathrm{double}\,(\mathrm{double}\,1)$ và trên $\mathrm{double}\,(\mathrm{double}\,1) \equiv \mathrm{Nat.add}\,(\mathrm{double}\,1)\,(\mathrm{double}\,1)$, và viết ra các bước. Trên $\mathrm{quad}\,1 \equiv 4$ nhân mất 32 bước. Vì sao phép rút gọn δ lười không tiết kiệm được bước nào ở đó?
:::

::: exercise exr:cic-compute {level=2 compute=true}
Hãy chạy `cic -env`, lệnh in ra môi trường của chương và các khai báo mà nó từ chối. So mỗi hàm đệ quy nguyên thủy với kết quả của `#print T.rec` trong Lean 4.36.0 cho cùng khai báo, và giải thích mỗi chỗ khác nhau.
:::

::: exercise exr:cic-lean {level=2 lean=true}
Trong Lean, hãy chạy `#print Nat.rec` và `#check @Nat.add`, rồi đọc động cơ, các tiền đề phụ và hai quy tắc. Chứng minh `Nat.add n 0 = n` bằng `rfl`. Sau đó chứng minh `Nat.add 0 n = n` bằng `Nat.rec`, và nói vì sao `rfl` không dùng được ở đó.
:::

::: lean exr:cic-lean
:::

::: exercise exr:cic-vec-iota {level=3}
Hãy kiểm tra bằng tay trường hợp ι trong chứng minh của @thm:cic-subject-reduction cho hàm đệ quy nguyên thủy `Vec.rec.{1}` mà `cic -env` in ra, tại tiền đề chính `Vec.cons α a n v`. Viết kiểu của mỗi phần, kiểu của vế trái, vế phải của bước ι và kiểu của nó, và phép chuyển đổi làm cho hai kiểu bằng nhau.
:::

::: exercise exr:cic-defeq-ends {level=3}
Cho $\mathcal{E}$ chỉ chứa tiên đề và định nghĩa, và bỏ η ra ngoài. Hãy chứng minh rằng @alg:cic-defeq dừng trên hai hạng thức $a$ và $b$ chuẩn hóa mạnh. Dùng quan hệ $s \succ s'$ khi $s \to s'$ hoặc $s'$ là một phần thực sự của $s$, quan hệ này không có dãy giảm vô hạn nào xuất phát từ một hạng thức chuẩn hóa mạnh.
:::

::: exercise exr:cic-nested-twice {level=3}
Cho `T` có một hàm tạo duy nhất `node : List (List T) → T`. Hãy viết khai báo tương hỗ của `T'`, `L1` và `L2` thay `List T` bằng `L1` và `List (List T)` bằng `L2`. Định nghĩa các ánh xạ $\varphi_1 : L1 \to \mathrm{List}\,T'$ và $\varphi_2 : L2 \to \mathrm{List}\,(\mathrm{List}\,T')$ cùng các nghịch đảo của chúng, và chứng minh một trong bốn đẳng thức của @thm:cic-nested-reduction cho chúng.
:::

::: exercise exr:cic-kernel-complete {level=3}
Cho $\mathcal{E}$ chứa `Nat` với các hàm tạo của nó và không có định nghĩa nào. Cho mảnh (fragment) gồm các hạng thức dựng từ biến, `Nat.zero`, `Nat.succ`, các λ-hạng thức $\lambda x{:}A.t$ và phép áp dụng, trong đó mỗi kiểu $A$ được dựng từ `Nat` và $\to$. Hãy chứng minh rằng @alg:cic-kernel chấp nhận mọi phán đoán $\mathcal{E}; \Gamma \vdash t : A$ đúng, với $t$ thuộc mảnh và với $A$ cùng các kiểu trong $\Gamma$ dựng từ `Nat` và $\to$. Vì sao chứng minh cần nhiều hơn khi thêm $\mathrm{Nat.rec}.\{1\}$?
:::

::: exercise exr:cic-coquand1990 {level=4 source=coquand1990}
Coquand và Paulin đã thêm các kiểu quy nạp vào phép tính các cấu trúc. Hãy so sánh hai cách để có các số. Cho $N = \Pi X{:}*.\,X \to (X \to X) \to X$ trong phép tính các cấu trúc, với số không, hàm kế tiếp và phép lặp. (1) Định nghĩa hàm đứng trước trên $N$ bằng các cặp, và đếm số bước nó cần trên chữ số $n$. Định nghĩa nó bằng `Nat.rec` và đếm số bước. (2) Với `Nat` quy nạp và $\mathrm{Nat.rec}.\{1\}$, chứng minh $\mathrm{Eq}\,\mathrm{Nat}\,0\,1 \to \mathrm{False}$. (3) Chứng tỏ rằng phép tính các cấu trúc không chứng minh được $\neg(\mathrm{Eq}\,N\,0\,1)$, với đẳng thức Leibniz, bằng một mô hình trong đó mỗi kiểu thuộc loại $*$ có nhiều nhất một phần tử.
:::

::: exercise exr:cic-werner1994 {level=4 source=werner1994}
@thm:cic-sn chỉ cho phép các hàm đệ quy nguyên thủy vào $\square$ đối với các kiểu quy nạp mà hàm tạo không nhận đối số nào có kiểu thuộc $\square$. Cho `U : Prop` có một hàm tạo duy nhất `mk : Prop → U`. (1) Giả sử `U` có một hàm đệ quy nguyên thủy vào `Type`. Hãy định nghĩa $\mathrm{El} : U \to \mathrm{Prop}$ với $\mathrm{El}\,(\mathrm{mk}\,A) \equiv A$. (2) Trong một lý thuyết mà hai chứng minh của một mệnh đề bằng nhau theo định nghĩa, như trong Lean, hãy suy ra một hạng thức có kiểu `False` bằng quy tắc chuyển đổi. (3) Điều kiện nào của @thm:cic-sn loại `U` ra, và Lean cho `U.rec` động cơ nào?
:::
