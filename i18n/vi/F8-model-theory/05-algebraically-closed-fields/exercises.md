---
title: "Bài tập"
source: content/F8-model-theory/05-algebraically-closed-fields/exercises.md
source_hash: "e3fed545"
translator: agent
reviewed_by: ""
---

::: exercise exr:acfm-resultant-values {level=1}
Cho $K$ là một trường đặc số $\neq 2$ và $t \in K$. Dùng @prop:acfm-common-root để chỉ ra rằng $x^2 - 1$ và $x^2 + t x + 1$ có một nghiệm chung trong $K$ khi và chỉ khi $t^2 = 4$. Tìm nghiệm chung khi $t = 2$ và khi $t = -2$.
:::

::: exercise exr:acfm-neither {level=1}
Cho $S = \{(x, y) \in \mathbb{C}^2 : x = 0 \vee y \neq 0\}$. Chỉ ra rằng $S$ định nghĩa được, rằng $S$ không phải là tập không điểm của một tập đa thức, và rằng phần bù của $S$ cũng không phải là một tập không điểm như thế.
:::

::: exercise exr:acfm-integers {level=1}
Chỉ ra rằng $\mathbb{Z}$ không phải là một tập con định nghĩa được của trường $\mathbb{C}$, kể cả khi dùng tham số.
:::

::: exercise exr:acfm-all-but-two {level=1}
1. Tìm một câu $\sigma$ sao cho $\operatorname{ACF}_p \models \sigma$ với mỗi số nguyên tố $p \neq 2$ và $\operatorname{ACF}_2 \models \neg \sigma$. Câu $\sigma$ có đúng trong $\mathbb{C}$ không?
2. Chỉ ra rằng với mỗi câu $\sigma$, tập các số nguyên tố $p$ sao cho $\operatorname{ACF}_p \models \sigma$ là hữu hạn hoặc có phần bù hữu hạn.
:::

::: exercise exr:acfm-two-curves {level=2}
Khử $y$ khỏi $\exists y \, (x^2 + y^2 = 1 \wedge x y = 1)$ trên $\mathbb{C}$. Những số thực $x$ nào thỏa mãn công thức này trong $\mathbb{R}$?
:::

::: exercise exr:acfm-real-squares {level=2}
Chỉ ra rằng tập các bình phương trong $\mathbb{R}$ định nghĩa được, và rằng tập này và phần bù của nó đều vô hạn. Từ đó suy ra rằng lý thuyết của trường $\mathbb{R}$ không có tính chất khử lượng từ.
:::

::: exercise exr:acfm-one-variable {level=2}
Cho $K$ là một trường đóng đại số và $f, g_1, \dots, g_m \in K[x]$. Giả sử $f$ bằng $0$ tại mỗi không điểm chung của các $g_i$. Không dùng @thm:acfm-nullstellensatz, chứng minh rằng $f^e \in (g_1, \dots, g_m)$ với một $e$ nào đó, và tìm $e$ nhỏ nhất dùng được cho mọi $f$ như vậy, theo các nghiệm của một ước chung lớn nhất của các $g_i$.
:::

::: exercise exr:acfm-prime-points {level=2}
Cho $k$ là một trường và $P$ là một iđêan nguyên tố của $k[x_1, \dots, x_n]$. Chỉ ra rằng có một trường đóng đại số $L \supseteq k$ và một điểm $a \in L^n$ sao cho $P = \{f : f(a) = 0\}$.
:::

::: exercise exr:acfm-no-root-function {level=2}
Chỉ ra rằng không có hàm $s \colon \mathbb{C} \to \mathbb{C}$ nào thỏa mãn $s(x)^2 = x$ với mọi $x$ mà định nghĩa được, kể cả khi dùng tham số.
:::

::: exercise exr:acfm-automorphisms {level=2}
Cho $\sigma$ là một tự đẳng cấu của trường $\mathbb{C}$ định nghĩa được với tham số. Chỉ ra rằng $\sigma$ là ánh xạ đồng nhất. Gợi ý: dùng @thm:acfm-functions và các quy tắc $\sigma(x + 1) = \sigma(x) + 1$ và $\sigma(x^2) = \sigma(x)^2$.
:::

::: exercise exr:acfm-lines {level=2}
Cho $K$ là một trường đóng đại số. Mỗi $v \in K^2 \setminus \{0\}$ cho ta đường thẳng $K v$ qua $0$. Gọi $E$ là quan hệ sau: hai bộ $(v_1, \dots, v_n)$ và $(w_1, \dots, w_n)$ gồm các điểm của $K^2$ có quan hệ $E$ nếu cả hai đều cho $n$ đường thẳng khác nhau và cho cùng một tập đường thẳng, hoặc nếu không bộ nào trong hai bộ cho $n$ đường thẳng khác nhau. Tìm một mã trong $K^{n + 1}$ cho mỗi lớp của $E$, và chứng minh rằng đó là một mã.
:::

::: exercise exr:acfm-rational-cube {level=2}
Chỉ ra rằng $x \mapsto x^3$ là một đơn ánh từ $\mathbb{Q}$ vào $\mathbb{Q}$ nhưng không là toàn ánh. Bước nào trong chứng minh của @thm:acfm-ax-grothendieck cần một trường đóng đại số?
:::

::: exercise exr:acfm-real-line {level=2}
Cho $f \in \mathbb{R}[x]$ sao cho $x \mapsto f(x)$ là đơn ánh trên $\mathbb{R}$. Chỉ ra rằng $f$ là toàn ánh. Khẳng định này có còn đúng với $\mathbb{Q}$ không?
:::

::: exercise exr:acfm-five {level=2 compute=true}
Hãy dùng gói `acf`. Với những số nguyên tố $p < 50$ nào, $x \mapsto x^5 + x$ là một song ánh của $\mathbb{F}_p$? Sau đó chỉ ra bằng tay rằng ánh xạ này không là đơn ánh trên $\overline{\mathbb{F}_p}$ với bất kỳ $p$ nào.
:::

::: exercise exr:acfm-onto-only {level=3}
Chỉ ra rằng $x \mapsto x^2$ là toàn ánh lên $\mathbb{C}$ và không là đơn ánh. Với $p$ lẻ, ánh xạ này là toàn ánh lên $\overline{\mathbb{F}_p}$ và không là đơn ánh. Tìm bước mà tại đó chứng minh của @thm:acfm-ax-grothendieck không còn dùng được cho khẳng định “toàn ánh kéo theo đơn ánh”.
:::

::: exercise exr:acfm-degree-one {level=3}
Cho $f_1, \dots, f_r \in K[x]$ có bậc không quá $d \geq 1$ và không có không điểm chung trong $\overline{K}$.

1. Chỉ ra rằng có các $g_i \in K[x]$ bậc không quá $d - 1$ sao cho $\sum_i g_i f_i = 1$. Gợi ý: chia cho một $f_i$ có bậc lớn nhất.
2. Chỉ ra rằng $d - 1$ là cần thiết đối với $x^d$ và $x - 1$.
:::

::: exercise exr:acfm-fixed-point {level=3}
Cho $G$ là một nhóm hữu hạn cấp $p^m$ với $p$ nguyên tố, và cho $K$ là một trường đóng đại số đặc số $\neq p$. Giả sử $G$ tác động lên $K^n$ sao cho mỗi $u \mapsto g u$ là một ánh xạ đa thức. Chỉ ra rằng có một điểm của $K^n$ được mọi phần tử của $G$ giữ cố định. Gợi ý: đếm các điểm bất động trong $\mathbb{F}_q^n$ với một $q \equiv 1 \pmod p$.
:::

::: exercise exr:acfm-inverse-p {level=4}
Cho $K$ là một trường đóng đại số đặc số $p > 0$, và cho $f \colon K^n \to K^n$ là một ánh xạ đa thức đơn ánh có ánh xạ ngược $g$.

1. Chỉ ra rằng có $e \geq 0$ sao cho mỗi ánh xạ $y \mapsto g_j(y)^{p^e}$ là một ánh xạ đa thức.
2. Tìm $e$ và $g$ khi $f(x, y) = (x, y^p + x)$.
:::

::: exercise exr:acfm-lean {level=2 lean=true}
Chứng minh trong Lean trường hợp $n = 1$ của @thm:acfm-ax-grothendieck. Bắt đầu từ phát biểu này.

```lean
theorem surjective_of_injective_eval {K : Type*} [Field K] [IsAlgClosed K]
    (f : Polynomial K) (hf : Function.Injective fun x => f.eval x) :
    Function.Surjective fun x => f.eval x
```

*Gợi ý.* Với $c \in K$, chỉ ra rằng $f - c$ có bậc $\neq 0$, vì nếu không thì $f(0) = f(1)$. Sau đó dùng `IsAlgClosed.exists_root` và `Polynomial.eq_C_of_degree_eq_zero`.
:::

## Cùng trao đổi

- Một người bạn nói: “Một câu đúng trong $\mathbb{C}$ thì đúng trong mọi trường có đặc số lớn.” Người bạn ấy phải thêm điều gì? Hãy xem @thm:acfm-lefschetz.
- Vì sao tính chất “đơn ánh” chuyển được từ $\overline{\mathbb{F}_p}$ xuống các trường hữu hạn $F$ bên trong, còn tính chất “toàn ánh” thì không?
- *Giảng lại.* Vẽ các bảng lập phương trong @fig:acfm-cubes, và giải thích cho một người bạn vì sao các trường hữu hạn chứng minh được một định lý về $\mathbb{C}$.
- Dự án: Mở rộng gói `acf` để gói này khử được một khối lượng từ $\exists x_1 \cdots \exists x_m$, và đo thời gian chạy trên các hệ ngẫu nhiên.
