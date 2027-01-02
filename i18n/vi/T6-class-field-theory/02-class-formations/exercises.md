---
title: "Bài tập"
source: content/T6-class-field-theory/02-class-formations/exercises.md
source_hash: "6e9bc1b1"
translator: agent
reviewed_by: ""
---

::: exercise exr:clfm-graded-one {level=1}
Cho $G$ là một nhóm hữu hạn, cho $n \geq 2$, và cho $G$ tác động lên $\mathbb{Z}/n$ bằng tác động tầm thường. Ta đồng nhất $\mathbb{Z}/n \otimes \mathbb{Z}/n$ với $\mathbb{Z}/n$ bằng $x \otimes y \mapsto xy$. Cho $a, b \in H^1(G, \mathbb{Z}/n)$.

1. Chỉ ra rằng $a \cup b = -\,b \cup a$ trong $H^2(G, \mathbb{Z}/n)$.
2. Chỉ ra rằng $2(a \cup a) = 0$, và rằng $a \cup a = 0$ khi $n$ lẻ.
:::

::: exercise exr:clfm-zhat-rec {level=1}
Lấy thành hệ lớp $(\widehat{\mathbb{Z}}, \mathbb{Z})$ của @ex:clfm-zhat.

1. Dùng @ex:clfm-zhat-rec để tính $\operatorname{rec}_{K_{12}/K_2}(5)$ như một phần tử của $2\widehat{\mathbb{Z}}/12\widehat{\mathbb{Z}}$.
2. Cho $\chi$ là đặc trưng của $\operatorname{Gal}(K_{12}/K_2)$ với $\chi(F_{K_2}) = \frac16$. Tính hai vế của @eq:clfm-character-formula với $a = 5$ mà không dùng kết quả của phần 1.
3. Những $a \in C_{K_2}$ nào có $\operatorname{rec}_{K_{12}/K_2}(a) = 0$? So sánh câu trả lời với $N_{K_{12}/K_2}C_{K_{12}}$.
:::

::: exercise exr:clfm-cyclic-pairing {level=2}
Cho $G$ là nhóm cyclic cấp $n \geq 2$ với phần tử sinh $\sigma$, và cho $G$ tác động lên $A = B = \mathbb{Z}/n$ bằng tác động tầm thường. Ta đồng nhất $A \otimes B$ với $\mathbb{Z}/n$ như trong @exr:clfm-graded-one.

1. Chỉ ra rằng $\widehat{H}^{-1}(G, B) = \mathbb{Z}/n$, $H^1(G, A) = \operatorname{Hom}(G, \mathbb{Z}/n)$ và $\widehat{H}^0(G, A \otimes B) = \mathbb{Z}/n$.
2. Dùng @eq:clfm-low để tính $[f] \cup [b] \in \widehat{H}^0(G, \mathbb{Z}/n)$ với một đồng cấu $f\colon G \to \mathbb{Z}/n$ và $b \in \mathbb{Z}/n$.
3. Với những $n$ nào thì phép ghép cặp $H^1(G, A) \times \widehat{H}^{-1}(G, B) \to \widehat{H}^0(G, \mathbb{Z}/n)$ bằng không? Với những $n$ nào thì nó đồng nhất mỗi nhóm với đối ngẫu của nhóm kia?
:::

::: exercise exr:clfm-cor-res {level=2}
Cho $K \subseteq K' \subseteq L$ là các trường của một thành hệ lớp với $L/K$ chuẩn tắc.

1. Kiểm tra rằng $\operatorname{cor}(\operatorname{res} u_{L/K}) = [K' : K]u_{L/K}$ theo hai cách: bằng @prop:tcoh-cor-res, và bằng các phần 1 và 3 của @prop:clfm-fundamental-class.
2. Chỉ ra rằng $\operatorname{res}\colon H^2(L/K) \to H^2(L/K')$ là toàn ánh, và tìm hạt nhân của nó.
3. Chỉ ra rằng $\operatorname{cor}\colon H^2(L/K') \to H^2(L/K)$ là đơn ánh, và tìm ảnh của nó.
:::

::: exercise exr:clfm-transfer-extreme {level=2}
Bài tập này xem xét phần 3 của @thm:clfm-functorial trong hai trường hợp cực đoan. Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp với $\Gamma = \operatorname{Gal}(L/K)$.

1. Cho $K' = L$, khi đó nhóm con là $H = 1$. Các phần 2 và 3 của @thm:clfm-functorial nói gì? Kiểm tra trực tiếp mỗi phát biểu từ @thm:clfm-reciprocity.
2. Cho $\Gamma \cong S_3$, và cho $K'$ là trường với $\operatorname{Gal}(L/K') = A_3$. Chỉ ra rằng $\operatorname{Ver}\colon \Gamma^{\mathrm{ab}} \to A_3$ là tầm thường, và suy ra rằng $C_K \subseteq N_{L/K'}C_L$.
:::

::: exercise exr:clfm-s3 {level=2}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp với $\operatorname{Gal}(L/K) \cong S_3$. Cho $E$ là trường với $\operatorname{Gal}(L/E) = A_3$, và cho $K''$ là một trường với $[L : K''] = 2$.

1. Chỉ ra rằng $E$ là mở rộng con abel lớn nhất của $L/K$, và rằng $[C_K : N_{L/K}C_L] = 2$.
2. Chỉ ra rằng $N_{K''/K}C_{K''} = C_K$, mặc dù $[K'' : K] = 3$.
3. Giải thích vì sao phần 2 không mâu thuẫn với @thm:clfm-norm-limitation.
:::

::: exercise exr:clfm-splitting-c2 {level=2}
Cho $G = \{1, \tau\}$, cho $C = \mathbb{Z}$ với tác động tầm thường, và cho $u = \delta\chi_\tau$ với $\chi_\tau(\tau) = \frac12$.

1. Chỉ ra rằng $\varphi(\tau, \tau) = 1$ và $\varphi = 0$ tại ba cặp còn lại cho một đối chu trình của $u$ có dạng mà @def:clfm-splitting-module dùng.
2. Viết ra tác động của $\tau$ lên $C(u) = \mathbb{Z} \oplus \mathbb{Z}x_\tau$.
3. Chỉ ra rằng $x_\tau$ và $1 - x_\tau$ tạo thành một cơ sở của $C(u)$ mà $\tau$ đổi chỗ cho nhau. Kết luận rằng $C(u) \cong \mathbb{Z}[G]$, và rằng $\widehat{H}^q(G, C(u)) = 0$ với mọi $q$.
:::

::: exercise exr:clfm-tate-sylow {level=3}
Cho $G$ là một nhóm hữu hạn, cho $C$ là một $G$-môđun, và cho $u \in H^2(G, C)$. Giả sử hai giả thiết của @thm:clfm-tate đúng với mỗi nhóm con $H$ của $G$ có cấp là một lũy thừa của một số nguyên tố. Chỉ ra rằng kết luận của @thm:clfm-tate vẫn đúng với $G$.
:::

::: exercise exr:clfm-qz {level=3}
Cho $G = \widehat{\mathbb{Z}}$, và cho $C = \mathbb{Q}/\mathbb{Z}$ với tác động tầm thường. Cho $K_m \subseteq K_n$ là các trường như trong @ex:clfm-zhat, và cho $\Gamma = \operatorname{Gal}(K_n/K_m)$ với $k = n/m > 1$.

1. Dùng dãy $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ để chỉ ra rằng $\widehat{H}^q(\Gamma, \mathbb{Q}/\mathbb{Z}) \cong \widehat{H}^{q+1}(\Gamma, \mathbb{Z})$ với mọi $q$.
2. Tìm $H^1(\Gamma, \mathbb{Q}/\mathbb{Z})$ và $H^2(\Gamma, \mathbb{Q}/\mathbb{Z})$. Những tiên đề nào của @def:clfm-formation không thỏa mãn?
3. Giải thích sự thất bại này trong một câu: điều gì xảy ra với các bậc?
:::

::: exercise exr:clfm-cup-unique {level=3}
Bài tập này cho thấy tính duy nhất trong @thm:clfm-cup cho ta điều gì.

1. Cho $c$ là một số nguyên. Chỉ ra rằng các ánh xạ $(a, b) \mapsto c\,(a \cup b)$ có các tính chất 1 và 3 của @thm:clfm-cup. Tính chất 2 buộc $c$ nhận giá trị nào?
2. Định nghĩa $a \cup' b = (-1)^{pq}\, t_*(b \cup a)$ với $a \in \widehat{H}^p(G, A)$ và $b \in \widehat{H}^q(G, B)$, với $t$ như trong phần 2 của @prop:clfm-cup-rules. Chỉ dùng các tính chất của $\cup$ để chỉ ra rằng $\cup'$ có các tính chất 1, 2 và 3 của @thm:clfm-cup.
3. Suy ra phần 2 của @prop:clfm-cup-rules từ tính duy nhất.
:::

::: exercise exr:clfm-zp {level=3}
Cho $p$ là một số nguyên tố, cho $G = \mathbb{Z}_p$, và cho $C = \mathbb{Z}$ với tác động tầm thường.

1. Chỉ ra rằng các nhóm con mở của $\mathbb{Z}_p$ là các nhóm $p^k\mathbb{Z}_p$ với $k \geq 0$. Viết $K_{p^k}$ cho trường với $G_{K_{p^k}} = p^k\mathbb{Z}_p$.
2. Chỉ ra rằng $(G, C)$ là một thành hệ lớp, với $\operatorname{inv}(\delta\chi) = \chi(F)$ cho $F = p^j + p^l\mathbb{Z}_p$ trong $\operatorname{Gal}(K_{p^l}/K_{p^j})$.
3. Tìm các ánh xạ thuận nghịch và các nhóm chuẩn của các tầng trên $K_1$.
4. Cho $\ell \neq p$ là một số nguyên tố. Chỉ ra rằng $\ell\mathbb{Z}$ là một nhóm con có chỉ số hữu hạn của $C_{K_1}$ nhưng không phải là một nhóm chuẩn.
:::

::: exercise exr:clfm-weil {level=3}
Cho $L/K$ là một tầng chuẩn tắc của một thành hệ lớp, cho $\Gamma = \operatorname{Gal}(L/K)$, và cho $\varphi$ là một đối chu trình của $u_{L/K}$ với $\varphi(1, \sigma) = \varphi(\sigma, 1) = 0$. Trên tập $W = C_L \times \Gamma$, đặt
$$ (a, \sigma)(b, \tau) = \big(a + \sigma b + \varphi(\sigma, \tau), \sigma\tau\big) . $$

1. Chỉ ra rằng $W$ là một nhóm với phần tử trung hòa $(0, 1)$. Chỉ ra rằng $a \mapsto (a, 1)$ nhúng $C_L$ thành một nhóm con chuẩn tắc với thương $\Gamma$.
2. Chỉ ra rằng phép liên hợp bởi $(0, \sigma)$ tác động lên $C_L$ như $\sigma$.
3. Lấy $(\widehat{\mathbb{Z}}, \mathbb{Z})$, tầng $K_n/K_1$, và đối chu trình $\varphi(\sigma^k, \sigma^l) = 1$ khi $k + l \geq n$ và $0$ trong các trường hợp khác, trong đó $\sigma = F_{K_1}$ và $0 \leq k, l < n$. Chỉ ra rằng $(a, \sigma^k) \mapsto na + k$ là một đẳng cấu $W \to \mathbb{Z}$.
:::

::: exercise exr:clfm-periodic {level=4 source=hambleton2014}
Cho $G$ là một nhóm hữu hạn. Ta nói rằng $G$ có *đối đồng điều tuần hoàn* khi có $n \neq 0$ và $g \in \widehat{H}^n(G, \mathbb{Z})$ sao cho $a \mapsto g \cup a$ là một đẳng cấu $\widehat{H}^k(G, A) \to \widehat{H}^{k+n}(G, A)$ với mọi $k$ và mọi $G$-môđun $A$.

1. Chỉ ra rằng mỗi nhóm con của một nhóm có đối đồng điều tuần hoàn cũng có đối đồng điều tuần hoàn.
2. Dùng sự kiện rằng mỗi phần tử của $H^q(C_p \times C_p, \mathbb{Z})$ với $q \geq 1$ có cấp $1$ hoặc $p$. Chỉ ra rằng $C_p \times C_p$ không có đối đồng điều tuần hoàn. Kết luận rằng mỗi nhóm con cấp $p^2$ của một nhóm có đối đồng điều tuần hoàn là nhóm cyclic.
3. Giả sử có một dãy khớp $0 \to \mathbb{Z} \to F_{n-1} \to \dots \to F_0 \to \mathbb{Z} \to 0$ của các $G$-môđun, với mỗi $F_i$ tự do trên $\mathbb{Z}[G]$. Chỉ ra rằng $\widehat{H}^k(G, A) \cong \widehat{H}^{k+n}(G, A)$ với mọi $k$ và $A$. Cho $n \geq 2$, và cho $G$ tác động tự do và theo ô lên một phức hữu hạn có số chiều $n - 1$ có kiểu đồng luân của $S^{n-1}$, với tác động tầm thường lên $H_{n-1}$. Khi đó các xích ô cho một dãy như vậy.
4. Nhóm $S_3$ có đối đồng điều tuần hoàn. Hãy đọc trong nguồn xem định lý nào nói rằng $S_3$ không tác động tự do bằng các phép đồng phôi lên một mặt cầu.
:::

::: exercise exr:clfm-compute-c6 {level=2 compute=true}
Cho $G$ là nhóm cyclic cấp $n$ với phần tử sinh $\sigma$, và cho $x_a \in H^1(G, \mathbb{Z}/n)$ là đồng cấu với $x_a(\sigma) = a$. Tính lớp của $\bar\sigma \cup (x_a \cup x_b)$ trong $\widehat{H}^0(G, \mathbb{Z}/n) = \mathbb{Z}/n$ với mọi $a, b$ và với $n = 5$ và $n = 6$. Dùng gói `examples/T6/cup` hoặc chương trình của riêng bạn. Giải thích hai bảng bằng @exr:clfm-graded-one.
:::

::: exercise exr:clfm-lean-zmod {level=2 lean=true}
Lấy tầng $K_n/K_1$ của thành hệ lớp $(\widehat{\mathbb{Z}}, \mathbb{Z})$, với $n \geq 1$. Ở đây $C^G = \mathbb{Z}$, $N_GC = n\mathbb{Z}$ và $G^{\mathrm{ab}} = G \cong \mathbb{Z}/n$. Vậy @cor:clfm-tate-ab nói rằng $C^G/N_GC \cong \mathbb{Z}/n$. Trong Lean, chứng minh rằng ánh xạ $\mathbb{Z} \to$ `ZMod n` là toàn ánh với hạt nhân $n\mathbb{Z}$.

```lean
import Mathlib

example (n : ℕ) :
    (Int.castAddHom (ZMod n)).ker = AddSubgroup.zmultiples (n : ℤ) ∧
      Function.Surjective (Int.castAddHom (ZMod n)) := by
  sorry
```
:::

## Cùng trao đổi

- Trong @ex:clfm-zhat, Frobenius cho mọi bất biến. Đối tượng nào đóng vai trò của Frobenius trong một thành hệ lớp bất kỳ, và các tiên đề dùng nó ở đâu?
- Định lý của Tate cần các giả thiết của nó với mọi nhóm con. Tìm chỗ trong chứng minh mà một nhóm con thực sự xuất hiện. Chứng minh có thể chạy được với các giả thiết chỉ cho $G$ hay không?
- *Dạy lại.* Giải thích trong năm phút vì sao nhóm chuẩn của một tầng chỉ thấy mở rộng con abel lớn nhất của nó. Dùng phép đếm chỉ số và một ví dụ với $S_3$.
