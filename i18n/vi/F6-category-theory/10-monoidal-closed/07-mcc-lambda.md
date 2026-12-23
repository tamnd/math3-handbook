---
title: Phạm trù đóng Descartes và phép tính lambda
source: content/F6-category-theory/10-monoidal-closed/07-mcc-lambda.md
source_hash: "f60535d2"
translator: agent
reviewed_by: ""
---

Một chương trình cộng hai số là một số hạng $x + y$ có hai biến tự do. Phép tính $\lambda$ có kiểu đơn giản viết các số hạng như vậy, và nó tạo ra các hàm từ chúng bằng phép trừu tượng hóa $\lambda$. Mục này đọc mỗi số hạng có biến tự do như một cấu xạ của một phạm trù đóng Descartes, và mỗi phép trừu tượng hóa như một chuyển vị.

## Kiểu và số hạng

Cố định một tập các kiểu cơ sở $o, o', \dots$. Các kiểu được dựng từ chúng bằng ba quy tắc: $1$ là một kiểu, và với các kiểu $A$ và $B$, tích $A \times B$ và kiểu hàm $A \to B$ là các kiểu. Một ngữ cảnh $\Gamma = x_1 : A_1, \dots, x_n : A_n$ liệt kê các biến khác nhau cùng với kiểu của chúng. Các số hạng và kiểu của chúng đến từ các quy tắc sau, trong đó $\Gamma \vdash t : B$ đọc là “$t$ có kiểu $B$ trong ngữ cảnh $\Gamma$”.

1. Mỗi $x_i$ có kiểu $A_i$, và cặp rỗng $\langle\rangle$ có kiểu $1$.
2. Nếu $s : A$ và $t : B$ thì $\langle s, t \rangle : A \times B$. Nếu $t : A \times B$ thì $\operatorname{fst} t : A$ và $\operatorname{snd} t : B$.
3. Nếu $s : A \to B$ và $t : A$ thì phép áp dụng $s \, t$ có kiểu $B$.
4. Nếu $\Gamma, x : A \vdash t : B$ thì $\Gamma \vdash \lambda x. t : A \to B$.

Phép tính này có các phương trình cũng như các số hạng. Quy tắc $\beta$, $(\lambda x. t) \, s = t[s / x]$, thay $s$ vào chỗ $x$, và quy tắc $\eta$, $\lambda x. g \, x = g$, đúng khi $x$ không tự do trong $g$. Các cặp có các quy tắc $\operatorname{fst} \langle s, t \rangle = s$, $\operatorname{snd} \langle s, t \rangle = t$ và $\langle \operatorname{fst} p, \operatorname{snd} p \rangle = p$, và mỗi số hạng kiểu $1$ bằng $\langle\rangle$.

## Số hạng như cấu xạ

Cho $\mathcal{C}$ là một phạm trù đóng Descartes, với một vật $[o]$ cho mỗi kiểu cơ sở. Đặt $[1] = 1$, $[A \times B] = [A] \times [B]$ và $[A \to B] = [B]^{[A]}$. Một ngữ cảnh cho tích $[\Gamma] = [A_1] \times \dots \times [A_n]$, và tích này là $1$ với ngữ cảnh rỗng. Bằng quy nạp theo các quy tắc, một số hạng $\Gamma \vdash t : B$ cho một cấu xạ $[t] \colon [\Gamma] \to [B]$:
$$ [x_i] = \pi_i , \qquad [\langle s, t \rangle] = \langle [s], [t] \rangle , \qquad [\operatorname{fst} t] = \pi_1 \circ [t] , \qquad [s \, t] = \operatorname{ev} \circ \langle [s], [t] \rangle , \qquad [\lambda x. t] = \widehat{[t]} . $$ {#eq:mcc-interpretation}
Ở đây $\langle\rangle$ đi tới cấu xạ $[\Gamma] \to 1$, và $\operatorname{snd}$ tương tự như $\operatorname{fst}$. Trong công thức cuối, $[t]$ là một cấu xạ $[\Gamma] \times [A] \to [B]$, và chuyển vị của nó (@eq:mcc-transpose) là một cấu xạ $[\Gamma] \to [B]^{[A]}$.

Trong $\mathsf{Set}$, cấu xạ $[t]$ là ánh xạ tính giá trị của $t$ từ các giá trị của các biến tự do của nó. @fig:mcc-lambda cho thấy số hạng $\lambda x. f(x, y)$ trong ngữ cảnh $y : B$.

::: figure fig:mcc-lambda {fig=f6-mcc-lambda width=0.95}
Số hạng $\lambda x. f(x, y)$ như một cấu xạ của một phạm trù đóng Descartes, và các giá trị của nó trong $\mathsf{Set}$. (a) Trong ngữ cảnh $y : B, x : A$, số hạng $f(x, y)$ là một cấu xạ $[f(x, y)] \colon B \times A \to C$. Số hạng $\lambda x. f(x, y)$ trong ngữ cảnh $y : B$ là chuyển vị $B \to C^A$ của nó, tức mũi tên nét đứt. (b) Với $A = \{0, 1\}$, $B = \{0, 1, 2\}$, $C = \{0, 1\}$ và $f(x, y) = x + y \bmod 2$, bảng liệt kê ánh xạ $\lambda x. f(x, y) \colon A \to C$ với mỗi $y$, dưới dạng cặp các giá trị của nó tại $0$ và $1$. Chương trình kiểm tra quy tắc $\beta$ với mọi $a$ và $y$, và quy tắc $\eta$ với cả $64$ ánh xạ $g \colon B \to C^A$.
:::

Các phương trình của phép tính này đúng trong mọi phạm trù đóng Descartes. Chứng minh dùng quy tắc thế $[t[s / x]] = [t] \circ \langle 1_{[\Gamma]}, [s] \rangle$, và quy tắc này suy ra bằng quy nạp theo $t$.

::: proposition prop:mcc-beta-eta (Các quy tắc $\beta$ và $\eta$ đúng) {lean="none: Mathlib không có phép tính lambda có kiểu đơn giản, không có phép thế các hạng thức và không có cách diễn giải các hạng thức trong một phạm trù đóng Descartes"}
Cho $\Gamma, x : A \vdash t : B$, $\Gamma \vdash s : A$ và $\Gamma \vdash g : A \to B$. Khi đó $[(\lambda x. t) \, s] = [t[s / x]]$, và $[\lambda x. g \, x] = [g]$.
:::

::: proof
Theo @eq:mcc-interpretation và @eq:mcc-transpose,
$$ [(\lambda x. t) \, s] = \operatorname{ev} \circ \langle \widehat{[t]}, [s] \rangle = \operatorname{ev} \circ (\widehat{[t]} \times 1_{[A]}) \circ \langle 1_{[\Gamma]}, [s] \rangle = [t] \circ \langle 1_{[\Gamma]}, [s] \rangle , $$
và đây là $[t[s / x]]$. Trong ngữ cảnh $\Gamma, x : A$, số hạng $g$ là $[g] \circ \pi_1$, nên $[g \, x] = \operatorname{ev} \circ \langle [g] \circ \pi_1, \pi_2 \rangle = \operatorname{ev} \circ ([g] \times 1_{[A]})$. Chuyển vị của nó là $[g]$, theo tính duy nhất trong @eq:mcc-transpose.
:::

Các quy tắc cho cặp và cho $1$ đúng theo định nghĩa của tích và của vật cuối. Vậy các số hạng mà các quy tắc làm cho bằng nhau cho các cấu xạ bằng nhau.

## Chứng minh, chương trình và cấu xạ

Hãy đọc một kiểu như một mệnh đề: $A \times B$ là “$A$ và $B$”, $A \to B$ là “$A$ kéo theo $B$”, và $1$ là “đúng”. Khi đó các quy tắc cho số hạng trở thành các quy tắc của suy diễn tự nhiên cho các phép nối này, và một số hạng kiểu $B$ trong ngữ cảnh $\Gamma$ là một chứng minh của $B$ từ các giả thiết $\Gamma$. Sự tương ứng này giữa chứng minh và chương trình là công của Curry và Howard. Lambek thêm cạnh thứ ba: chứng minh và chương trình là các cấu xạ của phạm trù đóng Descartes.

Kết quả của Lambek có hai chiều [@lambek1986]. Các kiểu và các số hạng, sai khác các phương trình ở trên, tạo thành phạm trù đóng Descartes tự do trên các kiểu cơ sở, và hàm tử mà nó cho tới $\mathcal{C}$ là phép diễn giải $t \mapsto [t]$. Ngược lại, mỗi phạm trù đóng Descartes có một ngôn ngữ nội tại, với các kiểu là các vật của nó và các số hạng là các cấu xạ của nó. Vậy một phương trình giữa các số hạng đúng trong mọi phạm trù đóng Descartes khi và chỉ khi các quy tắc chứng minh được nó.

Một đại số Heyting là một phạm trù đóng Descartes có nhiều nhất một cấu xạ giữa hai vật. Ở đó $[A \to B] = [A] \Rightarrow [B]$, và một số hạng chỉ nói rằng $[\Gamma] \le [B]$: chứng minh bị quên đi và chỉ còn lại tính chứng minh được.

## Lý thuyết kiểu và Lean {#sec:mcc-link-f7 link=F7,F4}

Mục này nối chương với F7 và F4, và phần còn lại của cuốn sách không phụ thuộc vào nó.

F7 phát triển [[simply-typed-lambda-calculus|phép tính $\lambda$ có kiểu đơn giản]] với các kiểu đơn giản của @def:stlc-type, các ngữ cảnh của @def:stlc-context và các phán đoán định kiểu của @def:stlc-typing. Các quy tắc của nó là các quy tắc của mục này cho các kiểu hàm. Sau đó F7 thêm các cặp và phát biểu [[curry-howard-correspondence|tương ứng Curry-Howard]] (@thm:cuho-curry-howard), với các hạng thức chứng minh của @def:cuho-proof-term. Phép diễn giải @eq:mcc-interpretation gửi các hạng thức chứng minh này tới các cấu xạ của mỗi phạm trù đóng Descartes, và @prop:mcc-beta-eta nói rằng các số hạng bằng nhau cho các cấu xạ bằng nhau.

Lean là một phép tính $\lambda$ có kiểu với nhiều phép tạo kiểu hơn hẳn. F4 giới thiệu các [[function-type|kiểu hàm]] của nó (@def:typ-function-type) và viết một hàm hai đối số theo hai cách (@ex:typ-two-ways): như một hàm trên các cặp và như một hàm trả về một hàm. Mathlib có song ánh của @thm:mcc-set-ccc cho các kiểu dưới tên `Equiv.curry`.

```lean
example (A B C : Type) : (A × B → C) ≃ (A → B → C) := Equiv.curry A B C

example (A B C : Type) : (A × B → C) ≃ (A → B → C) :=
  ⟨fun f a b => f (a, b), fun g p => g p.1 p.2, fun _ => rfl, fun _ => rfl⟩
```

Chứng minh thứ hai viết ra hai ánh xạ của @alg:mcc-curry. Các quy tắc $\beta$ và $\eta$ đúng trong Lean theo định nghĩa, nên `rfl` chứng minh rằng chúng là nghịch đảo của nhau.

::: check chk:mcc-lambda
1. Trong ngữ cảnh $y : B$, hãy tìm cấu xạ $[\lambda x. \langle x, y \rangle] \colon [B] \to ([A] \times [B])^{[A]}$ như chuyển vị của một cấu xạ $[B] \times [A] \to [A] \times [B]$, và mô tả nó trong $\mathsf{Set}$.
2. Trong ngữ cảnh $x : A, y : B$, hãy tính $[\operatorname{fst} \langle x, y \rangle]$ và kiểm tra rằng nó bằng $[x]$.
3. Trong đại số Heyting $\{0, 1\}$, hãy tính $[\lambda x. \lambda y. x]$ cho kiểu $A \to (B \to A)$, với cả bốn cách chọn $[A]$ và $[B]$.
:::
