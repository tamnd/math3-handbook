---
title: "Các trường chia đường tròn"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/08-bpq-link-a5.md
source_hash: "e0522586"
translator: agent
reviewed_by: ""
---

## Các trường chia đường tròn {#sec:bpq-a5-link link=A5}

Mục này nối chương với A5, và phần còn lại của cuốn sách không phụ thuộc vào nó.

Mục 7.4 cố ý tránh lý thuyết Galois. Khi có nó, các số đồng hành trở nên rõ ràng hơn. Cho $\zeta = e^{2\pi i/n}$. Theo A5, @thm:cycl-galois-group, nhóm Galois của $\mathbb{Q}(\zeta)$ trên $\mathbb{Q}$ gồm các tự đẳng cấu $\sigma_j$ với $\sigma_j(\zeta) = \zeta^j$, với các $j$ nguyên tố cùng nhau với $n$. Chứng minh dựa vào A5, @thm:cycl-irreducible: đa thức chia đường tròn $\Phi_n$ bất khả quy trên $\mathbb{Q}$.

Với $\alpha = c(\zeta)$ trong đó $c \in \mathbb{Q}[x]$, số đồng hành $c(\zeta^j)$ chính là $\sigma_j(\alpha)$. Vậy nó chỉ phụ thuộc vào $\alpha$, và không phụ thuộc vào cách chọn $c$. Khi đó @lem:bpq-galois-average nói rằng một số được mọi $\sigma_j$ giữ cố định thì nằm trong $\mathbb{Q}$. Đây là định lý cơ bản của lý thuyết Galois cho toàn bộ nhóm. Các tổng của @prop:bpq-primitive-sums là các tổng lũy thừa của các nghiệm của $\Phi_n$. Chúng là các số nguyên vì $\Phi_n$ có hệ số nguyên theo A5, @thm:cycl-integer-coeffs.

Lý thuyết Galois cũng làm ngắn @lem:bpq-average. Nếu $\alpha$ là một nghiệm của một đa thức monic $f \in \mathbb{Z}[x]$ thì mỗi $\sigma_j(\alpha)$ cũng vậy, vì $\sigma_j$ giữ cố định các hệ số của $f$. Vậy chỉ cần một số đồng hành là số nguyên đại số thì tất cả chúng đều là số nguyên đại số. Khi đó chứng minh của @thm:bpq-class-lemma chỉ cần $\alpha = \chi(g)/\chi(1)$, và không cần lớp của $g^j$. Đa thức $P(x) = \prod_j(x - \sigma_j(\alpha))$ là đa thức đặc trưng của phép nhân với $\alpha$ trên $\mathbb{Q}(\zeta)$. Hệ số tự do của nó là $\pm N(\alpha)$, chuẩn của $\alpha$. Chứng minh nói rằng một số nguyên đại số khác không có chuẩn với giá trị tuyệt đối không quá $1$ thì có chuẩn $\pm 1$.

Đa thức $P(x)$ cũng là một lũy thừa của đa thức tối tiểu của $\alpha$. Nếu $\alpha$ là một số nguyên đại số thì đa thức tối tiểu của nó có hệ số nguyên theo @prop:bpq-rational, và $P(x)$ cũng vậy. Vậy phép thử của @alg:bpq-central-character thất bại đúng khi giá trị không phải là một số nguyên đại số. Không có lý thuyết Galois, ta chỉ biết rằng một phép thử thành công chứng minh tính nguyên.

Bảng của $A_5$ cho thấy các sự kiện này trong thực tế. Ở đây $n = 5$, và $\sigma_2$ biến $\sqrt{5} = 2\zeta + 2\zeta^4 + 1$ thành $2\zeta^2 + 2\zeta^3 + 1 = -\sqrt{5}$. Vậy $\sigma_2$ hoán đổi $\varphi$ và $1 - \varphi$, và nó hoán đổi hai hàng $\chi_3$ và $\chi_3'$. Đặc trưng trung tâm $\omega_{\chi_3}$ nhận các giá trị $4\varphi = 2 + 2\sqrt{5}$ và $4(1 - \varphi) = 2 - 2\sqrt{5}$ trên hai lớp các $5$-chu trình. Đây là hai nghiệm của $x^2 - 4x - 16$, và $P(x) = (x^2 - 4x - 16)^2$ có bậc $4 = [\mathbb{Q}(\zeta) : \mathbb{Q}]$. Trung bình $\chi_3(g)/3 = \varphi/3$ có đa thức tối tiểu $x^2 - \frac{1}{3}x - \frac{1}{9}$, vì $\varphi(1 - \varphi) = -1$. Vậy $\varphi/3$ không phải là một số nguyên đại số. Điều này không mâu thuẫn với @thm:bpq-class-lemma: lớp có $12$ phần tử, và $\gcd(12, 3) = 3$.
