---
title: "Giả thuyết Vaught"
source: content/F8-model-theory/08-omitting-types/08-omty-vaught.md
source_hash: "6047fe56"
translator: agent
reviewed_by: ""
---

Cho đến nay ta đã thấy $I(T, \aleph_0)$ có thể bằng $1$, $3$ hoặc $\aleph_0$, và không bao giờ bằng $2$. Mục này chứng minh rằng số các kiểu không nhận giá trị nào nằm hẳn giữa $\aleph_0$ và $2^{\aleph_0}$. Sau đó, mục này phát biểu một định lý của Morley và một câu hỏi mở của Vaught.

## Số kiểu là đếm được hoặc bằng continuum

Định lý sau đúng cả với các lý thuyết không đầy đủ. Chứng minh dùng @lem:omty-binary-tree, và bổ đề này cho phép các lý thuyết như vậy.

::: theorem thm:omty-number-of-types (Số kiểu đếm được hoặc bằng continuum)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, cho $T$ là một tập $\mathcal{L}$-câu có mô hình, và cho $n \geq 1$. Khi đó $S_n(T)$ đếm được hoặc $|S_n(T)| = 2^{\aleph_0}$.
:::

::: proof
Có $\aleph_0$ công thức, và một kiểu là một tập công thức, nên $|S_n(T)| \leq 2^{\aleph_0}$. Giả sử $S_n(T)$ không đếm được. Ta gọi một tập cơ sở $[\varphi]$ là *lớn* nếu tập ấy không đếm được. Gọi $W$ là hợp của các tập cơ sở không lớn. Có đếm được tập như vậy, nên $W$ đếm được theo @thm:crd-union-bound.

Cho $[\varphi]$ là một tập lớn. Khi đó $[\varphi] \setminus W$ chứa hai kiểu $p \neq q$. Lấy $\psi \in p \setminus q$; khi đó $\neg\psi \in q$. Tập $[\varphi \wedge \psi]$ chứa $p \notin W$, nên là tập lớn, và $[\varphi \wedge \neg\psi] \ni q$ là tập lớn theo cùng lập luận ấy.

Gọi $\varphi_\emptyset$ là công thức $x_1 = x_1$; khi đó $[\varphi_\emptyset] = S_n(T)$ là tập lớn. Nếu $[\varphi_s]$ là tập lớn, ta lấy $\psi$ như trên và đặt $\varphi_{s0} = \varphi_s \wedge \psi$ và $\varphi_{s1} = \varphi_s \wedge \neg\psi$. Mỗi $[\varphi_s]$ là tập lớn nên khác rỗng, và một kiểu trong tập ấy được thực hiện trong một mô hình nào đó của $T$, nên $T \cup \{\exists x \, \varphi_s\}$ có một mô hình. Hai điều kiện còn lại của @lem:omty-binary-tree được thỏa mãn do cách chọn $\varphi_{s0}$ và $\varphi_{s1}$. Vậy $|S_n(T)| = 2^{\aleph_0}$.
:::

Từ “lớn” chỉ được dùng trong chứng minh này. Với một lý thuyết không nhỏ, định lý cho ta số các mô hình đếm được.

::: corollary cor:omty-not-small (Không nhỏ thì số mô hình bằng continuum)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn. Nếu $T$ không nhỏ, thì $I(T, \aleph_0) = 2^{\aleph_0}$.
:::

::: proof
Có một $S_n(T)$ không đếm được, nên $|S_n(T)| = 2^{\aleph_0}$ theo @thm:omty-number-of-types. Đặt $\kappa = I(T, \aleph_0)$, và cho $\mathfrak{M}_i$ với $i \in I$, trong đó $|I| = \kappa$, là các mô hình đếm được, mỗi lớp đẳng cấu lấy một mô hình.

*Cận dưới.* Mỗi $p \in S_n(T)$ được thực hiện bằng một bộ $a$ trong một mô hình $\mathfrak{N}$ nào đó, và mô hình này vô hạn vì $T$ đầy đủ. Theo @thm:mstr-downward, bộ $a$ nằm trong một cấu trúc con sơ cấp đếm được của $\mathfrak{N}$, và cấu trúc con ấy đẳng cấu với một $\mathfrak{M}_i$ nào đó. Vậy $\mathfrak{M}_i$ thực hiện $p$. Mỗi $\mathfrak{M}_i$ thực hiện nhiều nhất $\aleph_0$ kiểu, mỗi bộ trong $M_i^n$ cho một kiểu. Theo @thm:crd-union-bound, $2^{\aleph_0} \leq \kappa \cdot \aleph_0$. Nếu $\kappa$ đếm được, thì $\kappa \cdot \aleph_0 \leq \aleph_0$, mà điều này sai. Vậy $\kappa$ vô hạn, $\kappa \cdot \aleph_0 = \kappa$ theo @thm:crd-hessenberg, và $\kappa \geq 2^{\aleph_0}$.

*Cận trên.* Mỗi mô hình vô hạn đếm được đẳng cấu với một cấu trúc có miền $\mathbb{N}$. Một ký hiệu quan hệ có số ngôi $k$ được diễn giải bằng một tập con của $\mathbb{N}^k$, và một ký hiệu hàm có số ngôi $k$ được diễn giải bằng đồ thị của hàm, một tập con của $\mathbb{N}^{k+1}$. Vậy mỗi ký hiệu có nhiều nhất $2^{\aleph_0}$ cách diễn giải. Một cấu trúc trên $\mathbb{N}$ là một hàm từ tập đếm được $\mathcal{L}$ vào các cách diễn giải này, nên có nhiều nhất $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0}$ cấu trúc như vậy, theo phần 2 và 4 của @prop:crd-power-laws. Vậy $\kappa \leq 2^{\aleph_0}$.
:::

Sau @thm:omty-never-two và hệ quả này, ta chỉ còn phải xét các lý thuyết nhỏ. Với các lý thuyết ấy, $\mathfrak{M}_{\mathrm{pr}}$ và $\mathfrak{M}_{\mathrm{sat}}$ tồn tại, và mỗi mô hình đếm được nằm giữa hai mô hình này, như trong Mục 8.5.

## Định lý Morley và giả thuyết

Morley đã chứng minh rằng nếu số các mô hình đếm được không bằng $2^{\aleph_0}$, thì số ấy nhiều nhất là $\aleph_1$. Ta phát biểu định lý của ông mà không chứng minh. Chứng minh dùng logic vô hạn (infinitary logic) và lý thuyết tập hợp mô tả. Cuốn sách này không trình bày hai lý thuyết ấy.

::: theorem thm:omty-morley-aleph-one (Morley)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ. Khi đó $I(T, \aleph_0) \leq \aleph_1$ hoặc $I(T, \aleph_0) = 2^{\aleph_0}$ [@morley1970].
:::

**Giả thuyết Vaught** là phát biểu rằng mỗi lý thuyết đầy đủ $T$ trong một ngôn ngữ đếm được có $I(T, \aleph_0) \leq \aleph_0$ hoặc $I(T, \aleph_0) = 2^{\aleph_0}$. Vaught đã đặt câu hỏi này năm 1961 [@vaught1961]. Nếu giả thuyết continuum đúng, thì $\aleph_1 = 2^{\aleph_0}$, và định lý Morley cho ta phát biểu này. Vậy câu hỏi chỉ có nội dung khi giả thuyết continuum không đúng.

Shelah, Harrington và Makkai đã chứng minh giả thuyết này cho các lý thuyết $\omega$-ổn định của Chương 10 [@harringtonmakkaishelah1984]. Trong cuốn sách này, giả thuyết Vaught vẫn là một giả thuyết. Một số bản thảo cuối năm 2026 tuyên bố rằng một dạng mạnh hơn của giả thuyết này là sai. Phần ghi chú của chương này cho biết đó là dạng nào, và nêu tình trạng của các tuyên bố ấy.

::: check chk:omty-vaught

1. Nêu một ví dụ về một tập câu $T$ trong một ngôn ngữ đếm được có $|S_1(T)| = 2^{\aleph_0}$ và $T$ không đầy đủ.
2. Chứng minh của @cor:omty-not-small dùng giả thiết $T$ đầy đủ ở chỗ nào?
3. Vì sao @thm:omty-morley-aleph-one không trả lời câu hỏi của Vaught?
:::
