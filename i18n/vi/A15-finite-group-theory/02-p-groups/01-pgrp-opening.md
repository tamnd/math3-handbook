---
title: "Có bao nhiêu nhóm?"
source: content/A15-finite-group-theory/02-p-groups/01-pgrp-opening.md
source_hash: "e4cb9350"
translator: agent
reviewed_by: ""
---

Dưới đây là số nhóm cấp $2^n$, sai khác một phép đẳng cấu.

| $n$ | cấp $2^n$ | số nhóm |
| --- | --- | --- |
| 1 | 2 | 1 |
| 2 | 4 | 2 |
| 3 | 8 | 5 |
| 4 | 16 | 14 |
| 5 | 32 | 51 |
| 6 | 64 | 267 |
| 7 | 128 | 2328 |
| 8 | 256 | 56092 |
| 9 | 512 | 10494213 |
| 10 | 1024 | 49487367289 |

Các con số này lấy từ dãy A000679 của On-Line Encyclopedia of Integer Sequences [@oeisa000679]. Các nhóm có cấp không quá 2000 được dựng bằng máy tính vào khoảng năm 2000 [@besche2002]. Với cấp 1024, các nhóm chỉ được đếm chứ không được liệt kê. Con số được in ra đầu tiên là sai, và Burrell sửa lại nó vào năm 2022 [@burrell2022].

Với cấp $2048 = 2^{11}$, tính đến ngày 27 tháng 12 năm 2026 vẫn chưa biết con số chính xác. Nó ít nhất là 1774274800863737, theo một lời bình ngày 29 tháng 10 năm 2026 ở cùng dãy số đó. Hầu hết các nhóm mà cận này đếm có lớp lũy linh không quá 2. Mục 2.7 giải thích vì sao có nhiều nhóm như thế đến vậy.

Các cấp nhỏ cho cùng một bức tranh. Có 49910531351 nhóm có cấp không quá 2000 [@oeisa000001]. Trong số này, 99.15 phần trăm có cấp 1024. Tất cả các cấp còn lại cộng lại có 423164062 nhóm. Nếu bạn chọn ngẫu nhiên một nhóm có cấp không quá 2000, thì bạn được một 2-nhóm với khả năng hơn 99 phần trăm.

## Hai nhóm trông giống nhau

Một danh sách dài cần có cách để phân biệt các thành viên của nó. Ý tưởng đầu tiên là đếm số phần tử có mỗi cấp. Với các nhóm cấp 8, như thế là đủ. Với các nhóm cấp 16 thì không.

::: example ex:pgrp-look-alike (Hai nhóm cấp 16)
Cho $A = \mathbb{Z}/8 \times \mathbb{Z}/2$. Cho $M$ là tích nửa trực tiếp của một nhóm cyclic $\langle r \rangle$ cấp 8 và một nhóm $\langle s \rangle$ cấp 2, trong đó $s$ tác động theo $srs^{-1} = r^5$. Vì $5^2 = 25 \equiv 1 \pmod 8$, đây đúng là một tác động.

Nhóm $M$ không abel. Các phần tử của nó là $r^i$ và $r^is$ với $0 \le i < 8$, và
$$
(r^is)^2 = r^i (s r^i s^{-1}) s^2 = r^{6i} .
$$
Vậy $r^is$ có cấp 2 với $i = 0, 4$, có cấp 4 với $i = 2, 6$, và có cấp 8 với $i$ lẻ. Tính cả các lũy thừa của $r$, ta đếm được một phần tử cấp 1, ba phần tử cấp 2, bốn phần tử cấp 4 và tám phần tử cấp 8. Nhóm $A$ cũng có đúng bốn con số ấy.

Hai nhóm này còn có cùng số nhóm con của mỗi cấp: ba nhóm con cấp 2, ba nhóm con cấp 4 và ba nhóm con cấp 8. Một chương trình chỉ đọc những con số như thế không thấy khác biệt nào. Nhưng $A$ là nhóm abel, còn $M$ thì không.
:::

Vậy ta cần những bất biến nhìn thấy phép nhân. Chương này có một số bất biến như thế: lớp lũy linh, thương $P/\Phi(P)$ trong Mục 2.3, và các bình phương của các phần tử cùng với các hoán tử trong Mục 2.6. Người ta chưa biết một danh sách ngắn nào gồm các bất biến phân biệt được mọi $p$-nhóm.

## Những gì mọi p-nhóm đều có

A3 đã chứng minh rằng một $p$-nhóm $P \ne 1$ có tâm $Z(P) \ne 1$, và nó là một [[nilpotent-group|nhóm lũy linh]]. Bổ đề sau gom lại những hệ quả mà ta dùng thường xuyên.

::: lemma lem:pgrp-basic (Các sự kiện đầu tiên về p-nhóm) {lean="none: Mathlib có một số phần, và liên kết chưa được tạo"}
Cho $P$ là một $p$-nhóm, và cho $N \trianglelefteq P$ có cấp $p^a$ với $a \ge 1$.

1. $N \cap Z(P) \ne 1$. Nếu $|N| = p$, thì $N \le Z(P)$.
2. Có các nhóm con chuẩn tắc $1 = N_0 < N_1 < \dots < N_a = N$ của $P$ với $|N_i| = p^i$. Các phép liên hợp bởi các phần tử của $P$ tác động như phép đồng nhất trên mỗi thương $N_i/N_{i-1}$.
3. Mỗi nhóm con $H < P$ là một nhóm con chuẩn tắc của một $K \le P$ nào đó với $|K : H| = p$. Nói riêng, mỗi nhóm con tối đại của $P$ đều chuẩn tắc và có chỉ số $p$.
4. Nếu $P/Z(P)$ là cyclic, thì $P$ là abel.
:::

::: proof
1. Cho $P$ tác động lên $N$ bằng phép liên hợp. Các điểm bất động là các phần tử của $N \cap Z(P)$. Theo @prop:act-fixed-points-mod-p, số điểm bất động đồng dư với $|N|$ modulo $p$, nên nó là một bội của $p$. Nó không bằng 0, vì 1 là một điểm bất động. Vậy nó ít nhất là $p$. Nếu $|N| = p$, thì cả $N$ nằm trong tâm.

2. Ta quy nạp theo $a$. Theo phần 1, có một nhóm con $N_1 \le N \cap Z(P)$ cấp $p$, và nó chuẩn tắc trong $P$. Áp dụng giả thiết quy nạp cho nhóm con chuẩn tắc $N/N_1$ của $P/N_1$, rồi lấy các nghịch ảnh trong $P$. Thương $N_i/N_{i-1}$ là một nhóm con chuẩn tắc cấp $p$ trong $P/N_{i-1}$. Theo phần 1, nó nằm trong tâm của nhóm này, nên các phép liên hợp tác động như phép đồng nhất trên nó.

3. Theo @prop:solv-normalizers-grow, nhóm $N_P(H)$ lớn hơn $H$. Vậy $N_P(H)/H$ là một $p$-nhóm có nhiều hơn một phần tử, và nó có một nhóm con $K/H$ cấp $p$. Nếu $H$ là tối đại, thì $K = P$.

4. Giả sử $P/Z(P)$ được sinh ra bởi lớp của $x$. Khi đó mỗi phần tử của $P$ có dạng $x^iz$ với $z \in Z(P)$, và hai phần tử như thế giao hoán với nhau.
:::

Theo phần 2, một nhóm cấp $p^n$ có các nhóm con chuẩn tắc với mọi cấp $p^b$, $b \le n$. Vậy một $p$-nhóm được dựng từ $n$ tầng cấp $p$, và mỗi tầng nằm trong tâm của những gì ở phía trên nó. Mọi thứ phụ thuộc vào cách dán các tầng với nhau. Bảng trên cho thấy với mười tầng đã có hàng tỉ cách dán.

Phần 4 có một hệ quả nhỏ thường trở lại. Một nhóm cấp $p^2$ là abel, vì tâm của nó có cấp $p$ hoặc $p^2$ và thương là cyclic. Trong một nhóm không abel cấp $p^3$, tâm có cấp đúng bằng $p$.

::: check chk:pgrp-opening
1. Cho $B = \langle r, s \mid r^4 = s^4 = 1, \ srs^{-1} = r^{-1} \rangle$, một tích nửa trực tiếp cấp 16. Chứng minh rằng $B$ và $\mathbb{Z}/4 \times \mathbb{Z}/4$ có cùng số phần tử của mỗi cấp.
2. Chứng minh rằng một nhóm cấp $p^n$ có ít nhất $n + 1$ nhóm con chuẩn tắc. Khi nào nó có đúng $n + 1$ nhóm con?
3. Cho $P$ có cấp $p^4$. Nếu $P$ không abel, thì $Z(P)$ có thể có những cấp nào?
:::
