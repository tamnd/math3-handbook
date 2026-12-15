---
title: Trên một trường và trên các số nguyên
source: content/A3-groups/08-abelian-groups/07-fab-fields.md
source_hash: "55df11cc"
translator: agent
reviewed_by: ""
---

Dạng Smith của chương này có một bản song sinh trong A2, nơi các phần tử là đa thức thay cho số nguyên. Mục này so sánh hai dạng đó. Phần còn lại của sách không phụ thuộc vào nó.

## Dạng Smith trên $F[x]$ {#sec:fab-fields-link link=A2}

A2, Chương 7 nghiên cứu một ma trận vuông $M$ trên một trường $F$ thông qua ma trận $xI - M$, có các phần tử là đa thức trong $F[x]$. Vành $F[x]$ có phép chia có dư, trong đó bậc đóng vai trò của giá trị tuyệt đối. Vậy thuật toán của @sec:fab-smith chạy trên $F[x]$ mà không cần thay đổi: chọn một phần tử có bậc nhỏ nhất, chia, và lặp lại. Kết quả là [[smith-form|dạng Smith]] trên $F[x]$ của @def:rcf-smith-form, với các đa thức monic $d_1 \mid d_2 \mid \dots$ trên đường chéo, và tính duy nhất của nó được chứng minh bằng ước chung lớn nhất của các định thức con, như trong @prop:fab-smith-minors.

[[invariant-factors|Các nhân tử bất biến]] của $M$ là các phần tử đường chéo của dạng Smith này, và chúng cho [[rational-canonical-form|dạng chính tắc hữu tỉ]] của $M$ (@thm:rcf-rational-form). [[elementary-divisors|Các ước sơ cấp]] của $M$ là các lũy thừa của đa thức bất khả quy mà các nhân tử bất biến tách thành. Hai lý thuyết khớp nhau từng dòng một.

| Trên $\mathbb{Z}$, chương này | Trên $F[x]$, A2, Chương 7 |
| --- | --- |
| một nhóm abel hữu hạn sinh $G$ | không gian $F^n$ với $x$ tác động như $M$ |
| một ma trận quan hệ $A$ | ma trận $xI - M$ |
| $P$ và $Q$ unimodular, $\det = \pm 1$ | $P$ và $Q$ khả nghịch với $\det$ là hằng số khác không |
| các nhân tử bất biến $d_1 \mid \dots \mid d_t$ trong $\mathbb{Z}$ | các nhân tử bất biến $d_1 \mid \dots \mid d_s$ trong $F[x]$ |
| $G \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ | $M$ đồng dạng với dạng chính tắc hữu tỉ |
| các ước sơ cấp $p^a$ | các ước sơ cấp, là lũy thừa của đa thức bất khả quy |
| $\lvert G \rvert = d_1 \cdots d_t$ | $\chi_M = d_1 \cdots d_s$ |
| số mũ của $G$ là $d_t$ | đa thức tối tiểu của $M$ là $d_s$ |

Dòng cuối nói rằng số mũ của một nhóm abel hữu hạn và đa thức tối tiểu của một ma trận đóng cùng một vai trò: mỗi cái là phần tử nhỏ nhất triệt tiêu mọi thứ. Nền tảng chung của hai cột là lý thuyết môđun trên một miền ideal chính, một vành trong đó mọi ideal được sinh bởi một phần tử, như $\mathbb{Z}$ và $F[x]$. A4, Chương 9 chứng minh định lý cấu trúc một lần cho mọi vành như thế, và cả hai cột của bảng đều là trường hợp riêng của nó.
