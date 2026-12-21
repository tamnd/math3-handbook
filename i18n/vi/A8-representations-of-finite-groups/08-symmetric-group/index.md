---
title: "Biểu diễn của nhóm đối xứng"
source: content/A8-representations-of-finite-groups/08-symmetric-group/index.md
source_hash: "e7e9367c"
translator: agent
reviewed_by: ""
---

Chương 4 đã tìm năm đặc trưng bất khả quy của $S_4$ và đặt tên cho chúng là $1$, $\operatorname{sgn}$, $\chi_2$, $\chi_3$ và $\chi_3'$ (@sec:ctab-opening). Các tên này chỉ ghi lại thứ tự mà ta đã tìm ra các đặc trưng. Nhóm $S_{10}$ có $42$ đặc trưng bất khả quy, và những cái tên kiểu này không giúp được gì ở đó. Có một quy tắc nào đặt cho mỗi đặc trưng bất khả quy của $S_n$ một cái tên, cùng một cách tính đặc trưng đó từ tên của nó không? Các lớp của $S_n$ tương ứng với các phân hoạch của $n$, nên số đặc trưng bất khả quy bằng số phân hoạch. @fig:symr-opening vẽ năm phân hoạch của $4$ dưới dạng các hàng ô, mỗi phân hoạch kèm theo lớp tương ứng của $S_4$. Chương này gắn một đặc trưng bất khả quy với mỗi phân hoạch.

::: figure fig:symr-opening {fig=a8-symr-opening width=0.95}
Năm phân hoạch của $4$ dưới dạng biểu đồ Young, mỗi biểu đồ nằm trên một hoán vị có kiểu chu trình đó và cỡ của lớp của hoán vị ấy trong $S_4$. Biểu đồ $(4)$ ứng với các $4$-chu trình, và biểu đồ $(1, 1, 1, 1)$ ứng với phần tử đơn vị. Chương này gắn với mỗi biểu đồ một đặc trưng bất khả quy của $S_4$.
:::

Công cụ là một môđun hoán vị $M^\lambda$ cho mỗi phân hoạch $\lambda$. Nhóm $S_n$ tác động lên các cách chia $\{1, \dots, n\}$ thành các hàng có cỡ $\lambda_1, \lambda_2, \dots$, và $M^\lambda$ là biểu diễn hoán vị của tác động này. Đặc trưng $\xi^\lambda$ của nó dễ tính, nhưng không bất khả quy. Công thức Mackey của Chương 6 cho thấy $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$ có đúng một đặc trưng bất khả quy chung, trong đó $\varepsilon$ là đặc trưng dấu và $\lambda'$ là phân hoạch liên hợp. Ta gọi đặc trưng chung này là $\chi^\lambda$. Một thứ tự bộ phận trên các phân hoạch, thứ tự trội, kiểm soát các thành phần còn lại của $\xi^\lambda$. Vậy quá trình Gram-Schmidt biến các $\xi^\lambda$ thành bảng của $S_n$. Mục cuối thu hẹp các $\chi^\lambda$ về $A_n$. Chương 9 dựng một môđun cho mỗi $\chi^\lambda$ và tính bậc của nó. Một gói Go liệt kê các lớp, tính các $\xi^\lambda$, và tìm bảng của $S_5$ và $S_6$.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm các lớp của $S_n$ và tính cấp $z_\lambda$ của một tâm hóa tử;
- vẽ biểu đồ Young, tìm phân hoạch liên hợp, và so sánh các phân hoạch theo thứ tự trội;
- dựng môđun hoán vị Young $M^\lambda$ và tính đặc trưng của nó bằng cách đếm các tabloid bất động;
- chứng minh rằng $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$ có chung đúng một đặc trưng bất khả quy $\chi^\lambda$, và rằng các đặc trưng này là tất cả các đặc trưng bất khả quy của $S_n$;
- tính bảng của $S_n$ với $n$ nhỏ bằng quá trình Gram-Schmidt;
- thu hẹp các đặc trưng bất khả quy của $S_n$ về $A_n$.

## Kiến thức cần có

Từ A3, bạn cần kiểu chu trình của một hoán vị (@def:alt-cycle-type), phép liên hợp trong $S_n$ (@thm:alt-conjugacy), cỡ của các lớp (@prop:alt-class-size) và các lớp bị tách trong $A_n$ (@prop:alt-class-split). Từ Chương 1, bạn cần biểu diễn dấu (@prop:rgal-sign-standard). Từ Chương 3, bạn cần tích trong của các đặc trưng (@def:chor-inner-product), các hệ thức trực giao (@thm:chor-orthogonality), phép thử $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility) và số các đặc trưng bất khả quy (@cor:chor-sum-squares). Từ Chương 5, bạn cần các đặc trưng cảm sinh (@thm:indr-induced-character), luật thuận nghịch Frobenius (@thm:indr-frobenius-reciprocity), cảm sinh đặc trưng tầm thường (@prop:indr-induced-perm), công thức tích (@prop:indr-push-pull) và các tác động bắc cầu kép (@thm:indr-doubly-transitive). Từ Chương 6, bạn cần các lớp kép (@def:mck-double-coset), các số đan xen (@cor:mck-intertwining) và phép thu hẹp về một nhóm con chỉ số $2$ (@cor:mck-index-two). Từ D1, bạn cần các phân hoạch số nguyên và các phân hoạch liên hợp.
