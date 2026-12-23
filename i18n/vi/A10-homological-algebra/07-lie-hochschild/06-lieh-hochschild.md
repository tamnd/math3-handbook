---
title: "Đối đồng điều Hochschild"
source: content/A10-homological-algebra/07-lie-hochschild/06-lieh-hochschild.md
source_hash: "909559a5"
translator: agent
reviewed_by: ""
---

## Song môđun

Cho $A$ là một đại số trên $k$. Một *$A$-song môđun* là một không gian vectơ $M$ với một tác động trái và một tác động phải của $A$, sao cho $(am)b = a(mb)$. Hai tác động của $k$ trùng nhau. Chẳng hạn, $A$ là một song môđun, và $\operatorname{Hom}_k(M, N)$ cũng vậy với các môđun trái $M$ và $N$, với $(afb)(m) = a f(bm)$. Đặt
$$ A^e = A \otimes_k A^{\mathrm{op}} , $$ {#eq:lieh-enveloping-algebra}
**đại số bao của một đại số kết hợp**, ở đây là của $A$. Một song môđun chính là một $A^e$-môđun trái, với $(a \otimes b)m = amb$.

Với song môđun $M$, cho $C^n(A, M) = \operatorname{Hom}_k(A^{\otimes n}, M)$ là không gian các ánh xạ $n$-tuyến tính, và đặt
$$ \begin{aligned} (bf)(a_1, \dots, a_{n+1}) = {} & a_1 f(a_2, \dots, a_{n+1}) + \sum_{i=1}^{n} (-1)^i f(\dots, a_ia_{i+1}, \dots) \\ & + (-1)^{n+1} f(a_1, \dots, a_n)\,a_{n+1} . \end{aligned} $$ {#eq:lieh-b}

::: definition def:lieh-hochschild (Đối đồng điều Hochschild) {lean="none: Mathlib không có đối đồng điều Hochschild"}
**Phức Hochschild** của $A$ với giá trị trong $M$ là $C^\bullet(A, M)$ với vi phân $b$. Đối đồng điều của nó là **đối đồng điều Hochschild** $HH^n(A, M)$. Ta viết $HH^n(A)$ cho $HH^n(A, A)$.
:::

Công thức với $n = 0$ là $(bm)(a) = am - ma$. Với $n = 1$ và $n = 2$, ta có
$$ \begin{aligned} (bf)(a_1, a_2) &= a_1f(a_2) - f(a_1a_2) + f(a_1)a_2 , \\ (bf)(a_1, a_2, a_3) &= a_1f(a_2, a_3) - f(a_1a_2, a_3) + f(a_1, a_2a_3) - f(a_1, a_2)a_3 . \end{aligned} $$ {#eq:lieh-b-low}
Dòng thứ hai là điều kiện @eq:lieh-opening-cocycle của phần mở đầu.

::: theorem thm:lieh-ext (Đối đồng điều Hochschild là Ext) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Ta có $b^2 = 0$, và $HH^n(A, M) \cong \operatorname{Ext}^n_{A^e}(A, M)$ với mọi $n$.
:::

::: proof
Cho $B_n = A \otimes_k A^{\otimes n} \otimes_k A$, một $A^e$-môđun tự do với cơ sở $1 \otimes \omega \otimes 1$, trong đó $\omega$ chạy trên một cơ sở của $A^{\otimes n}$. Định nghĩa $B_n \to B_{n-1}$ bằng
$$ b'(a_0 \otimes \dots \otimes a_{n+1}) = \sum_{i=0}^{n} (-1)^i a_0 \otimes \dots \otimes a_ia_{i+1} \otimes \dots \otimes a_{n+1} , $$ {#eq:lieh-bar}
và đặt $B_{-1} = A$, với $b'\colon B_0 \to A$ là phép nhân. Các ánh xạ này tuyến tính trên $A^e$. Cho $s(\omega) = 1 \otimes \omega$. Trong $b's(\omega)$, số hạng với $i = 0$ là $\omega$, và các số hạng khác là $-sb'(\omega)$. Vậy $b's = 1 - sb'$. Do đó
$$ b'^2s = b'(1 - sb') = b' - (1 - sb')b' = sb'^2 . $$
Mà $b'^2 = 0$ trên $B_1$, vì phép nhân có tính kết hợp. Các phần tử $s(\omega)$ sinh ra $B_{n+1}$ như một $A$-môđun trái, nên $b'^2 = 0$ ở mọi bậc bằng quy nạp. Đẳng thức $b's + sb' = 1$ là một phép co, nên $B \to A$ là một giải thức của $A$ gồm các $A^e$-môđun tự do.

Một ánh xạ $A^e$-tuyến tính $B_n \to M$ chính là một ánh xạ tuyến tính $f\colon A^{\otimes n} \to M$. Hợp thành của nó với $b'$, tại $1 \otimes a_1 \otimes \dots \otimes a_{n+1} \otimes 1$, là @eq:lieh-b. Vậy $C^\bullet(A, M) = \operatorname{Hom}_{A^e}(B_\bullet, M)$ không có dấu, và các dấu $\varepsilon_n$ của @eq:exto-epsilon không làm thay đổi đối đồng điều.
:::

Một lớp ở bậc $0$ là một phần tử $m$ với $am = ma$ với mọi $a$. Vậy $HH^0(A)$ là tâm của $A$. Một đối chu trình bậc $1$ là một **phép suy dẫn vào một song môđun**, tức một ánh xạ tuyến tính $D\colon A \to M$ với
$$ D(ab) = a D(b) + D(a) b . $$ {#eq:lieh-leibniz}
Các đối bờ $a \mapsto am - ma$ là các phép suy dẫn trong. Vậy $HH^1(A, M)$ là không gian các phép suy dẫn modulo các phép suy dẫn trong, như với các đại số Lie.

## Đại số tách được

::: definition def:lieh-separable (Đại số tách được) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Đại số $A$ là một **đại số tách được** trên $k$ nếu $A$ là một $A^e$-môđun xạ ảnh. Ta cũng nói rằng $A$ là tách được.
:::

::: theorem thm:lieh-separable (Các đại số tách được) {lean="none: phát biểu dùng các đại số tách được, mà Mathlib không có"}
Các điều kiện sau tương đương.

1. $A$ là tách được.
2. Có một phần tử $p = \sum_i u_i \otimes v_i$ của $A \otimes_k A$ với $\sum_i u_iv_i = 1$ và $ap = pa$ với mọi $a \in A$. Ở đây $a(u \otimes v) = au \otimes v$ và $(u \otimes v)a = u \otimes va$.
3. $HH^n(A, M) = 0$ với mọi song môđun $M$ và mọi $n \geq 1$.
4. $HH^1(A, M) = 0$ với mọi song môđun $M$.
:::

::: proof
Cho $\mu\colon A \otimes_k A \to A$ là phép nhân. Nó là một đồng cấu toàn ánh của các song môđun, và $A \otimes_k A$ là tự do trên $A^e$.

*1 kéo theo 3* và *3 kéo theo 4* suy ra từ @thm:lieh-ext.

*4 kéo theo 2.* Cho $I = \ker \mu$, một song môđun. Ánh xạ $D(a) = 1 \otimes a - a \otimes 1$ là một phép suy dẫn vào $I$, vì $aD(b) + D(a)b = a \otimes b - ab \otimes 1 + 1 \otimes ab - a \otimes b$. Theo 4, có $q \in I$ với $D(a) = aq - qa$. Đặt $p = 1 \otimes 1 + q$. Khi đó $\mu(p) = 1$ và $ap - pa = a \otimes 1 - 1 \otimes a + D(a) = 0$.

*2 kéo theo 1.* Ánh xạ $s\colon A \to A \otimes_k A$ với $s(a) = ap$ là một đồng cấu của các song môđun, và $\mu s = 1$. Vậy $A$ là một hạng tử trực tiếp của một $A^e$-môđun tự do.
:::

::: example ex:lieh-separable (Tách được và không tách được)
1. Với $A = M_n(k)$, lấy $p = \sum_i E_{i1} \otimes E_{1i}$. Khi đó $\sum_i E_{i1}E_{1i} = 1$, và $E_{ab}p = E_{a1} \otimes E_{1b} = pE_{ab}$. Vậy $M_n(k)$ là tách được.
2. Nếu $A$ và $B$ là tách được với các phần tử $p$ và $p'$, thì $A \times B$ là tách được với $p + p'$. Vậy mỗi $M_{n_1}(k) \times \dots \times M_{n_r}(k)$ là tách được.
3. Cho $G$ là một nhóm hữu hạn có cấp khác $0$ trong $k$. Khi đó $p = |G|^{-1}\sum_g g \otimes g^{-1}$ cho thấy $k[G]$ là tách được.
4. Cho $k$ có đặc số $p$, và cho $t \in k$ không có căn bậc $p$ trong $k$. Khi đó $K = k[x]/(x^p - t)$ là một trường. Đạo hàm $d/dx$ đưa $x^p - t$ đến $0$, nên nó là một phép suy dẫn của $K$. Nó khác $0$, do đó không là phép suy dẫn trong. Vậy $K$ không tách được.
:::

::: proposition prop:lieh-separable-semisimple (Các đại số tách được là nửa đơn) {lean="none: phát biểu dùng các đại số tách được, mà Mathlib không có"}
Một đại số tách được là một vành nửa đơn. Nếu $k$ đóng đại số, thì mọi đại số nửa đơn có số chiều hữu hạn là tách được.
:::

::: proof
Cho $N$ là một môđun con của một $A$-môđun trái $L$, và cho $r\colon L \to N$ là một ánh xạ tuyến tính với $r(n) = n$ với $n \in N$. Với $p$ như trong @thm:lieh-separable, đặt $r'(l) = \sum_i u_i r(v_il)$. Đẳng thức $ap = pa$ cho $r'(al) = a r'(l)$. Với $n \in N$, ta có $r'(n) = \sum_i u_iv_in = n$. Vậy $L = N \oplus \ker r'$ như các môđun, và $A$ là nửa đơn. Khẳng định thứ hai suy ra từ @cor:artw-closed và @ex:lieh-separable.
:::

Đây là phép lấy trung bình trong chứng minh của định lý Maschke [@maschke1899], với $p$ thay cho tổng trên nhóm. Khẳng định thứ hai đúng với mọi trường hoàn chỉnh $k$, nói riêng với mọi trường có đặc số $0$ và mọi trường hữu hạn [@weibel1994, Chapter 9]. Phần 4 của ví dụ cho thấy nó sai nếu không có điều kiện này.

::: check chk:lieh-hochschild
1. Kiểm tra $b^2 = 0$ với $m \in C^0(A, M)$.
2. Chỉ ra rằng $\operatorname{Ext}^n_A(M, N) \cong HH^n(A, \operatorname{Hom}_k(M, N))$ với $n = 0$.
3. Tính $HH^1(k \times k)$ từ @eq:lieh-leibniz.
:::
