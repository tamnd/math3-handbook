---
title: Dãy khớp và hàm tử khớp
source: content/F6-category-theory/09-abelian-categories/05-abc-exact.md
source_hash: "2696d943"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa dãy khớp trong một phạm trù abel, và các hàm tử bảo toàn chúng. Một hàm tử có thể bảo toàn tính khớp ở bên trái, ở bên phải hoặc ở cả hai bên. Các hàm tử Hom là khớp trái, và chúng không nhất thiết khớp phải. Một liên hợp phải là khớp trái, và một liên hợp trái là khớp phải.

## Dãy khớp

Cho $\mathcal{A}$ là abel, và cho $f \colon A \to B$ và $g \colon B \to C$ thỏa $g f = 0$. Theo @thm:abc-coimage-image, $f = i e$ với $i \colon \operatorname{im} f \to B$ là ảnh và $e = \bar f q$ là toàn cấu. Khi đó $g i e = 0$, nên $g i = 0$, và $i$ phân tích qua hạt nhân $j \colon \ker g \to B$ thành $i = j w$. Dãy $A \to B \to C$ là khớp tại $B$ khi $w$ là một đẳng cấu, tức là khi $i$ là một hạt nhân của $g$. Một dãy gồm nhiều cấu xạ là khớp khi nó khớp tại mỗi vật ở bên trong. Trong $\mathsf{Mod}_R$ điều này nói rằng $f(A) = \ker g$, và với các không gian vectơ, đó là [[exact-sequence|dãy khớp]] của A2 (@def:quo-exact-sequence).

Một [[short-exact-sequence|dãy khớp ngắn]] là một dãy khớp $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$. Tính khớp tại $A$ nói rằng $f$ là đơn cấu, tính khớp tại $C$ nói rằng $g$ là toàn cấu, và khi đó tính khớp tại $B$ nói rằng $f$ là một hạt nhân của $g$. Theo điều kiện 3 của @def:abc-abelian, $g$ cũng là một đối hạt nhân của $f$. Tương tự, $0 \to A \to B \to C$ khớp đúng khi $A \to B$ là một hạt nhân của $B \to C$, và $A \to B \to C \to 0$ khớp đúng khi $B \to C$ là một đối hạt nhân của $A \to B$. Sau đây là ba ví dụ.

1. *Nhóm abel hữu hạn.* @fig:abc-exact cho thấy $0 \to \mathbb{Z}/4 \to \mathbb{Z}/12 \to \mathbb{Z}/3 \to 0$ và hai dãy có các nhóm ở ngoài là $\mathbb{Z}/2$. Trong một dãy khớp ngắn của các nhóm hữu hạn, $|B| = |A| \, |C|$, vì $C \cong B / f(A)$.
2. *Không gian vectơ.* Trong $\mathsf{Vect}_K$ mọi dãy khớp ngắn đều chẻ ra: $B \cong A \oplus C$ (@prop:quo-split).
3. *Dãy chẻ ra.* Với các môđun $A$ và $C$, dãy $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ là khớp. Các [[split-exact-sequence|dãy khớp chẻ ra]] của A4 (@def:modh-split) là các dãy đẳng cấu với nó (@thm:modh-split). Dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ không chẻ ra, vì $\mathbb{Z}/4 \not\cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$.

Gói kiểm tra tính khớp của một dãy các ánh xạ giữa các nhóm abel hữu hạn bằng cách liệt kê các hạt nhân và các ảnh.

::: algorithm alg:abc-exact (Tính khớp của một dãy các nhóm abel hữu hạn)
1. với mỗi cặp ánh xạ liên tiếp $f_k \colon A_k \to A_{k + 1}$, $f_{k + 1} \colon A_{k + 1} \to A_{k + 2}$
2. | đặt $I = \{f_k(x) : x \in A_k\}$ và $N = \{y \in A_{k + 1} : f_{k + 1}(y) = 0\}$
3. | nếu $I \ne N$, trả về sai
4. trả về đúng
:::

::: lean alg:abc-exact
:::

Bước 2 áp dụng $f_k$ cho $|A_k|$ phần tử của $A_k$ và $f_{k + 1}$ cho $|A_{k + 1}|$ phần tử của $A_{k + 1}$. Vậy chi phí là $O(|A_1| + \dots + |A_m|)$ lần tính giá trị của các ma trận. Một dãy khớp ngắn còn cần $f_1$ là đơn cấu và $f_m$ là toàn cấu, và các phương thức `IsMono` và `IsEpi` kiểm tra điều này. Đây là vòng lặp.

```go file=examples/F6/abelian/abelian.go region=exact
for k := 0; k+1 < len(fs); k++ {
    f, g := fs[k], fs[k+1]
    if !equalSets(f.Image(), g.Kernel()) { // im f = ker g in A_{k+1}
        return false
    }
}
```

## Hàm tử khớp

Một [[additive-functor|hàm tử cộng tính]] gửi các cấu xạ không đến các cấu xạ không, nên nó gửi một dãy có $g f = 0$ đến một dãy có $F(g) F(f) = 0$. Nó không nhất thiết bảo toàn tính khớp.

::: definition def:abc-exact-functor (Hàm tử khớp)
Cho $F \colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính giữa các phạm trù abel. Khi đó $F$ là một **hàm tử khớp trái** nếu với mỗi dãy khớp ngắn $0 \to A \to B \to C \to 0$ của $\mathcal{A}$, dãy $0 \to F(A) \to F(B) \to F(C)$ là khớp. Nó là một **hàm tử khớp phải** nếu $F(A) \to F(B) \to F(C) \to 0$ khớp với mỗi dãy như vậy. Nó là một **hàm tử khớp** nếu nó khớp trái và khớp phải, tức là nếu nó gửi các dãy khớp ngắn đến các dãy khớp ngắn.
:::

::: lean def:abc-exact-functor
:::

Một hàm tử khớp trái gửi mỗi dãy khớp $0 \to A \to B \to C$ đến một dãy khớp. Thật vậy, $A \to B \to \operatorname{im}(B \to C) \to 0$ là khớp ngắn, và $\operatorname{im}(B \to C) \to C$ là đơn cấu. Một hàm tử khớp trái bảo toàn các đơn cấu, như trường hợp $0 \to A \to B \to B/A \to 0$ cho thấy. Vậy $F(\operatorname{im}) \to F(C)$ là đơn cấu, và hạt nhân của $F(B) \to F(C)$ là $F(A)$. Vậy một hàm tử là khớp trái đúng khi nó bảo toàn các hạt nhân. Đối ngẫu lại, một hàm tử là khớp phải đúng khi nó bảo toàn các đối hạt nhân.

::: theorem thm:abc-hom-left-exact (Các hàm tử Hom là khớp trái)
Cho $\mathcal{A}$ là abel, và cho $X$ là một vật. Nếu $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ khớp, thì
$$ 0 \to \operatorname{Hom}(X, A) \xrightarrow{f_\ast} \operatorname{Hom}(X, B) \xrightarrow{g_\ast} \operatorname{Hom}(X, C) $$
là một dãy khớp các nhóm abel, trong đó $f_\ast(h) = f h$. Nếu $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ khớp, thì $0 \to \operatorname{Hom}(C, X) \xrightarrow{g^\ast} \operatorname{Hom}(B, X) \xrightarrow{f^\ast} \operatorname{Hom}(A, X)$ khớp, trong đó $g^\ast(h) = h g$. Vậy $\operatorname{Hom}(X, -) \colon \mathcal{A} \to \mathsf{Ab}$ và $\operatorname{Hom}(-, X) \colon \mathcal{A}^{\mathrm{op}} \to \mathsf{Ab}$ là khớp trái.
:::

::: proof
Các ánh xạ $f_\ast$ và $g_\ast$ là đồng cấu nhờ tính song tuyến tính. Vì $f$ là đơn cấu, $f h = f h'$ cho $h = h'$, nên $f_\ast$ là đơn ánh. Vì $g f = 0$, ta có $g_\ast f_\ast = 0$, nên ảnh của $f_\ast$ nằm trong hạt nhân của $g_\ast$. Cho $h \colon X \to B$ với $g h = 0$. Cấu xạ $f$ là một hạt nhân của $g$, nên $h = f u$ với một $u \colon X \to A$ nào đó, và $h = f_\ast(u)$. Vậy hạt nhân của $g_\ast$ nằm trong ảnh của $f_\ast$, và dãy là khớp.

Khẳng định thứ hai là khẳng định thứ nhất cho phạm trù abel $\mathcal{A}^{\mathrm{op}}$, trong đó $C \to B \to A \to 0$ đảo chiều thành $0 \to C \to B \to A$, và $\operatorname{Hom}_{\mathcal{A}^{\mathrm{op}}}(X, -) = \operatorname{Hom}_{\mathcal{A}}(-, X)$. Đây là nguyên lý đối ngẫu (@thm:cat-duality).
:::

::: lean thm:abc-hom-left-exact
:::

Chứng minh này là tính chất phổ dụng của hạt nhân, đọc trên các phần tử của $\operatorname{Hom}(X, B)$. Nó cũng suy ra từ @thm:lim-hom-preserves, vì hạt nhân là một giới hạn. Hàm tử $\operatorname{Hom}(X, -)$ không nhất thiết khớp phải. @fig:abc-left-exact áp dụng $\operatorname{Hom}(\mathbb{Z}/2, -)$ cho một dãy khớp ngắn, và @exr:abc-hom-not-right-exact kiểm tra các chi tiết.

::: figure fig:abc-left-exact {fig=f6-abc-left-exact width=0.9}
Hàm tử $\operatorname{Hom}(\mathbb{Z}/2, -)$ bảo toàn tính khớp của $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ ở đầu bên trái, nhưng không ở đầu bên phải. Bên trái: dãy khớp ngắn $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$, với các ánh xạ $2$ và phép rút gọn modulo $2$. Bên phải: ảnh của nó qua $\operatorname{Hom}(\mathbb{Z}/2, -)$ là $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$, vì một ánh xạ $\mathbb{Z}/2 \to A$ là một phần tử $a$ của $A$ với $2a = 0$. Dãy $0 \to 0 \to 0 \to \mathbb{Z}/2$ là khớp, nhưng ánh xạ $0 \to \mathbb{Z}/2$ không là toàn ánh. Chương trình tìm các phần tử $a$ với $2a = 0$ trong $\mathbb{Z}$, trong số các số nguyên từ $-50$ đến $50$, và trong $\mathbb{Z}/2$, rồi kiểm tra rằng ảnh của ánh xạ cuối cùng có $1$ trong $2$ phần tử.
:::

## Liên hợp và tính khớp

::: proposition prop:abc-adjoint-exact (Các hàm tử liên hợp khớp ở một bên)
Cho $F \colon \mathcal{A} \to \mathcal{B}$ và $G \colon \mathcal{B} \to \mathcal{A}$ là các hàm tử cộng tính giữa các phạm trù abel với $F \dashv G$. Khi đó $G$ là khớp trái và $F$ là khớp phải.
:::

::: proof
Hàm tử $G$ là một [[right-adjoint|liên hợp phải]], nên nó bảo toàn mọi giới hạn (@thm:adj-preserves-limits). Một hạt nhân của $g \colon B \to C$ là một bộ cân bằng của $g$ và $0$, và $G(0) = 0$. Vậy $G$ gửi một hạt nhân của $g$ đến một hạt nhân của $G(g)$. Nếu $0 \to A \to B \to C$ khớp, thì $A \to B$ là một hạt nhân của $B \to C$. Vậy $G(A) \to G(B)$ là một hạt nhân của $G(B) \to G(C)$, và $0 \to G(A) \to G(B) \to G(C)$ là khớp. Khẳng định cho $F$ là đối ngẫu, và @exr:abc-prove-adjoint viết nó ra.
:::

::: lean prop:abc-adjoint-exact
:::

Sau đây là ba ví dụ.

1. *Tensor và Hom.* Trên $\mathsf{Ab}$, $- \otimes B \dashv \operatorname{Hom}(B, -)$ (@exr:adj-kan). Vậy $- \otimes B$ là khớp phải, và $\operatorname{Hom}(B, -)$ là khớp trái, như @thm:abc-hom-left-exact cũng cho thấy. Áp dụng cho $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, hàm tử $- \otimes \mathbb{Z}/2$ cho $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$. Dãy này khớp, nhưng ánh xạ thứ nhất không là đơn ánh, nên $- \otimes \mathbb{Z}/2$ không khớp trái.
2. *Rút gọn modulo $2$.* Hàm tử $A \mapsto A/2A$ từ $\mathsf{Ab}$ vào $\mathsf{Vect}_{\mathbb{F}_2}$ là liên hợp trái của phép nhúng, vì mỗi đồng cấu từ $A$ vào một nhóm $V$ với $2V = 0$ triệt tiêu trên $2A$. Vậy nó khớp phải. Nó đẳng cấu với $- \otimes \mathbb{Z}/2$, và ví dụ thứ nhất cho thấy nó không khớp trái.
3. *Quên phép nhân vô hướng.* Hàm tử quên $U \colon \mathsf{Mod}_R \to \mathsf{Ab}$ có liên hợp trái $A \mapsto R \otimes A$ và liên hợp phải $A \mapsto \operatorname{Hom}(R, A)$. Vậy $U$ vừa khớp trái vừa khớp phải, và nó là khớp. Điều này khớp với kiểm tra trực tiếp: các hạt nhân và các ảnh của môđun là các hạt nhân và các ảnh của các nhóm nền của chúng.

Một tương đương giữa các phạm trù abel là khớp, vì nó vừa là một liên hợp trái vừa là một liên hợp phải. Hàm tử $\mathsf{Ab} \to \mathsf{Mod}_{\mathbb{Z}}$ của @prop:eqv-ab-zmod là một ví dụ. Mục liên kết ở cuối @sec:abc-embedding nêu tên các môđun $P$ mà với chúng $\operatorname{Hom}(P, -)$ là khớp.

::: check chk:abc-exact
1. Dãy $0 \to \mathbb{Z}/3 \xrightarrow{4} \mathbb{Z}/12 \xrightarrow{1} \mathbb{Z}/4 \to 0$ có khớp không? Ở đây $4$ nghĩa là $x \mapsto 4x$ và $1$ là phép rút gọn modulo $4$.
2. Áp dụng $\operatorname{Hom}(\mathbb{Z}/3, -)$ cho dãy của câu 1. Kết quả có khớp ở bên phải không?
3. Hàm tử $A \mapsto A \oplus A$ trên $\mathsf{Ab}$ có khớp không?
:::
