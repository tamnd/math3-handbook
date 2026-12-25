---
title: Đơn tử siêu lọc
source: content/F6-category-theory/08-monads/06-mnd-ultrafilter.md
source_hash: "fe846e28"
translator: agent
reviewed_by: ""
---

Một danh sách là một tích hình thức và một tập con là một hợp hình thức. Một siêu lọc là một giới hạn hình thức. Mục này dựng đơn tử siêu lọc trên $\mathsf{Set}$, và phát biểu định lý của Manes: các đại số của nó là các không gian Hausdorff compact.

## Hàm tử và đơn vị

Nhắc lại rằng một siêu lọc trên một tập $X$ là một [[set-filter|bộ lọc]] $\mathcal{U}$ trên $X$ chứa $A$ hoặc $X \setminus A$ với mỗi $A \subseteq X$ (F3, @def:club-ultrafilter). Gọi $\beta X$ là tập các siêu lọc trên $X$. Với một ánh xạ $f \colon X \to Y$, đặt $\beta f(\mathcal{U}) = f(\mathcal{U}) = \{B \subseteq Y : f^{-1}(B) \in \mathcal{U}\}$, là một siêu lọc theo @prop:fil-image-ultrafilter. Đơn vị $\eta_X(x) = \{A \subseteq X : x \in A\}$ gửi $x$ đến siêu lọc chính của nó.

Trên một tập hữu hạn, mọi siêu lọc đều là siêu lọc chính (@prop:club-finite-principal). Vậy $\eta_X \colon X \to \beta X$ là một song ánh khi $X$ hữu hạn. @fig:mnd-ultrafilter cho thấy $3$ siêu lọc trên $3$ điểm.

::: figure fig:mnd-ultrafilter {fig=f6-mnd-ultrafilter width=0.95}
Các siêu lọc của một tập $3$ điểm $X$ là các siêu lọc chính của nó, nên $\beta X = X$. Mỗi ô hình cho thấy $8$ tập con của $X = \{a, b, c\}$ qua biểu đồ Hasse của chúng, với $4$ phần tử của một siêu lọc được tô màu. Trái: siêu lọc gồm các tập chứa $a$. Giữa: của $b$. Phải: của $c$. Trong $256$ họ các tập con của $X$, có đúng $3$ họ là siêu lọc, và chúng là các siêu lọc chính của $a$, $b$ và $c$. Chương trình liệt kê các họ đóng với giao hữu hạn và với tập lớn hơn, không chứa $\varnothing$, và chứa $A$ hoặc phần bù của nó với mỗi $A$.
:::

Trên một tập vô hạn, các tập có phần bù hữu hạn tạo thành một bộ lọc. Theo bổ đề siêu lọc (@thm:club-ultrafilter-exists), nó nằm trong một siêu lọc, và siêu lọc này không chứa tập hữu hạn nào, nên nó không phải siêu lọc chính. Vậy $\beta \mathbb{N}$ lớn hơn $\mathbb{N}$. Gói `monad` liệt kê các siêu lọc trên $\{0, \dots, n - 1\}$ theo @alg:mnd-ultrafilter.

::: algorithm alg:mnd-ultrafilter (Siêu lọc trên một tập hữu hạn)
1. với mỗi họ $\mathcal{F}$ các tập con của $X$
2. | loại $\mathcal{F}$ nếu $\varnothing \in \mathcal{F}$ hoặc $X \notin \mathcal{F}$
3. | với mỗi $A \subseteq X$: loại $\mathcal{F}$ trừ khi có đúng một trong hai tập $A$ và $X \setminus A$ thuộc $\mathcal{F}$
4. | với mỗi $A, B \subseteq X$: loại $\mathcal{F}$ nếu $A \in \mathcal{F}$, $A \subseteq B$ và $B \notin \mathcal{F}$, hoặc nếu $A, B \in \mathcal{F}$ và $A \cap B \notin \mathcal{F}$
5. | ghi nhận $\mathcal{F}$
:::

::: lean alg:mnd-ultrafilter
:::

Có $2^{2^n}$ họ và mỗi phép kiểm tra tốn $O(4^n)$ bước, nên chương trình dừng ở $n = 4$. Nó tìm được đúng $n$ siêu lọc, tất cả đều là siêu lọc chính. Đây là phép kiểm tra một họ, với các tập con được biểu diễn bằng mặt nạ bit.

```go file=examples/F6/monad/monad.go region=ultrafilter
ok := !in(0) && in(full)
for a := 0; a <= full && ok; a++ {
    if in(a) == in(full&^a) { // exactly one of A and X \ A
        ok = false
    }
    for b := 0; b <= full && ok; b++ {
        if in(a) && a&b == a && !in(b) { // upward closed
            ok = false
        }
        if in(a) && in(b) && !in(a&b) { // closed under ∩
            ok = false
        }
    }
}
```

## Phép nhân

Với $A \subseteq X$, đặt $\widehat{A} = \{\mathcal{U} \in \beta X : A \in \mathcal{U}\}$. Khi đó $\widehat{A \cap B} = \widehat{A} \cap \widehat{B}$, $\widehat{X \setminus A} = \beta X \setminus \widehat{A}$ và $\widehat{\varnothing} = \varnothing$. Với một siêu lọc $\mathfrak{U}$ trên $\beta X$, đặt
$$ \mu_X(\mathfrak{U}) = \{A \subseteq X : \widehat{A} \in \mathfrak{U}\} . $$
Ba quy tắc cho $\widehat{A}$ cho thấy $\mu_X(\mathfrak{U})$ là một siêu lọc trên $X$. Các luật của đơn tử là những phép tính với các tập này.

1. $\mu_X(\eta_{\beta X}(\mathcal{U})) = \{A : \mathcal{U} \in \widehat{A}\} = \mathcal{U}$.
2. $\eta_X^{-1}(\widehat{A}) = A$, nên $\mu_X(\beta \eta_X(\mathcal{U})) = \{A : \eta_X^{-1}(\widehat{A}) \in \mathcal{U}\} = \mathcal{U}$.
3. $\mu_X^{-1}(\widehat{A})$ là tập các $\mathfrak{U}$ với $\widehat{A} \in \mathfrak{U}$, tức là tập $\widehat{\widehat{A}}$ của $\beta \beta X$. Vậy cả $\mu_X(\beta \mu_X(\mathfrak{W}))$ và $\mu_X(\mu_{\beta X}(\mathfrak{W}))$ đều bằng $\{A : \widehat{\widehat{A}} \in \mathfrak{W}\}$.

Tính tự nhiên suy ra từ $(\beta f)^{-1}(\widehat{B}) = \widehat{f^{-1}(B)}$ theo cùng cách đó. Đây là đơn tử siêu lọc.

## Định lý Manes

Trong một [[hausdorff-space|không gian Hausdorff]] [[top-compact-space|compact]] $X$, mọi siêu lọc $\mathcal{U}$ đều hội tụ (@thm:fil-compact-ultrafilters), và nó có nhiều nhất một giới hạn (@thm:fil-closure-filters). Viết $\lim \mathcal{U}$ cho giới hạn đó.

::: theorem thm:mnd-manes (Manes)
Cho $X$ là một không gian Hausdorff compact. Khi đó $(X, \lim)$ là một đại số trên đơn tử siêu lọc, và mọi ánh xạ liên tục giữa các không gian Hausdorff compact là một cấu xạ đại số. Ngược lại, mọi đại số $(X, a)$ đều đến theo cách này từ đúng một tôpô Hausdorff compact trên $X$, và mọi cấu xạ đại số đều liên tục. Vậy phạm trù Eilenberg-Moore của đơn tử siêu lọc đẳng cấu với $\mathsf{CHaus}$.
:::

::: proof
Ta chứng minh hai khẳng định đầu, và @exr:mnd-manes chứng minh chiều ngược lại. Đặt $a = \lim$. Siêu lọc chính của $x$ chứa mọi lân cận của $x$, nên nó hội tụ tới $x$, và $a \circ \eta_X = 1$.

Cho $\mathfrak{U}$ là một siêu lọc trên $\beta X$, và đặt $y = a(\beta a(\mathfrak{U}))$. Cho $V$ là một tập mở với $y \in V$. Vì $\beta a(\mathfrak{U})$ hội tụ tới $y$, tập $a^{-1}(V) = \{\mathcal{F} : \lim \mathcal{F} \in V\}$ thuộc $\mathfrak{U}$. Nếu $\lim \mathcal{F} \in V$, thì $V \in \mathcal{F}$, vì $V$ mở. Vậy $a^{-1}(V) \subseteq \widehat{V}$, và $\widehat{V} \in \mathfrak{U}$. Điều này nói rằng $V \in \mu_X(\mathfrak{U})$. Vậy $\mu_X(\mathfrak{U})$ hội tụ tới $y$, và $a(\mu_X(\mathfrak{U})) = y$ theo tính duy nhất của giới hạn. Đây là luật kết hợp.

Cho $f \colon X \to Y$ liên tục. Nếu $\mathcal{U}$ hội tụ tới $x$, thì $f(\mathcal{U})$ hội tụ tới $f(x)$ (@thm:fil-closure-filters). Vậy $f(\lim \mathcal{U}) = \lim \beta f(\mathcal{U})$, nghĩa là $f$ là một cấu xạ đại số.
:::

::: lean thm:mnd-manes
:::

Sau đây là ba ví dụ.

1. Một không gian rời rạc hữu hạn là Hausdorff compact. Ở đây $\beta X = X$ và ánh xạ cấu trúc là nghịch đảo của $\eta_X$.
2. Trong $[0, 1]$, một siêu lọc chứa các tập $[0, 1/n)$ với mọi $n$ hội tụ tới $0$. Ánh xạ cấu trúc chọn ra giới hạn, như một dãy chọn ra giới hạn của nó.
3. Đại số tự do $(\beta X, \mu_X)$ là compact hóa Stone-Čech của không gian rời rạc $X$, với các tập $\widehat{A}$ là một cơ sở của các tập mở. Với $X$ hữu hạn, nó là $X$.

Hàm tử quên $\mathsf{CHaus} \to \mathsf{Set}$ là phép bao hàm vào $\mathsf{Top}$ theo sau bởi $U$. Cả hai đều có liên hợp trái (@prop:aft-stone-cech, @prop:adj-discrete-indiscrete), nên nó có một liên hợp trái (@prop:adj-compose). Đơn tử của nó là đơn tử siêu lọc (@exr:mnd-chaus), nên theo định lý Manes hàm tử này là hàm tử đơn tử. Vậy một không gian Hausdorff compact là một tập với một phép toán có số ngôi vô hạn, là giới hạn của một siêu lọc, thỏa mãn hai luật.

::: check chk:mnd-ultrafilter
1. Với $X = \{a, b\}$ và $A = \{a\}$, $\widehat{A} \subseteq \beta X$ là gì?
2. Vì sao không có siêu lọc nào trên $\mathbb{N}$ chứa mọi tập có phần bù hữu hạn lại nằm trong ảnh của $\eta_{\mathbb{N}}$?
3. Không gian $(0, 1]$ là Hausdorff. Tìm một siêu lọc trên nó không có giới hạn.
:::
