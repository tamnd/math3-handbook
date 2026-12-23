---
title: "Mã và sự tồn tại của thiết kế"
source: content/D5-coding-theory/11-assmus-mattson/07-asm-limits.md
source_hash: "4de34f8c"
translator: agent
reviewed_by: ""
---

Đến đây, một mã cho ta một thiết kế. Ngược lại, một thiết kế cho ta một mã, và các trọng số của mã này có thể chỉ ra rằng thiết kế không tồn tại.

## Mặt phẳng cấp 10

Một mặt phẳng xạ ảnh cấp $m \ge 2$ là một hệ Steiner $S(2, m + 1, m^2 + m + 1)$. Với $m$ là lũy thừa của một số nguyên tố, có một mặt phẳng như vậy: các điểm và các khối của nó là các không gian con số chiều 1 và 2 của $\mathbb{F}_m^3$. Các điều kiện chia hết đúng với mọi $m$, vì $\lambda_1 = m + 1$ và $b = m^2 + m + 1$. Vậy chúng cho phép các mặt phẳng cấp 6 và 10. Năm 1949, R. H. Bruck và H. J. Ryser loại trừ cấp 6 [@bruck1949]. Lập luận của họ không loại trừ cấp 10.

Giả sử có một mặt phẳng cấp 10. Nó có 111 điểm và 111 đường thẳng, mỗi đường thẳng có 11 điểm. Gọi $C$ là mã nhị phân độ dài 111 sinh bởi các đường thẳng. Khoảng cách tối thiểu của nó là 11, và các từ trọng số 11 của nó là các đường thẳng (@exr:asm-plane-code). Số chiều của nó là 56, và mọi trọng số của nó có số dư 0 hoặc 3 khi chia cho 4. Từ $11 \dots 1$ thuộc $C$, nên $A_i = A_{111-i}$ [@lam1991].

Các sự kiện này còn để lại ba số chưa biết. Theo đồng nhất thức MacWilliams, $A_{12}$, $A_{15}$ và $A_{16}$ xác định mọi $A_i$. Các cuộc tìm kiếm chỉ ra rằng không mặt phẳng nào có từ với các trọng số này. Vậy cả ba số đều bằng 0, và các trọng số sẽ là các trọng số trong @fig:asm-plane10, với $A_{19} = 24675$ [@lam1991]. Trong phần cuối của cuộc tìm kiếm, C. Lam, L. Thiel và S. Swiercz chỉ ra rằng cũng không mặt phẳng nào có từ trọng số 19.

::: figure fig:asm-plane10 {fig=d5-asm-plane10 width=1}
Số từ có mỗi trọng số $i \le 55$ mà mã của một mặt phẳng xạ ảnh cấp 10 sẽ có, theo thang lôgarit. Không có mặt phẳng như vậy, nên mã đó cũng không tồn tại. Trọng số 19 dẫn đến mâu thuẫn.
:::

::: proposition prop:asm-lam (Lam, Thiel và Swiercz) {lean="none: a computer search of many hours by Lam, Thiel and Swiercz; there is no proof in Lean"}
Không có hệ Steiner $S(2, 11, 111)$. Vậy không có mặt phẳng xạ ảnh cấp 10.
:::

Chứng minh dựa trên một tính toán dài [@lam1989]. Chính Lam đã bàn về các lỗi phần cứng có thể xảy ra [@lam1991]. Năm 2021, một chương trình thứ hai thực hiện lại một phần chính của cuộc tìm kiếm, với các chứng nhận mà các chương trình khác có thể kiểm tra [@bright2021]. Vậy các điều kiện chia hết, và cả bất đẳng thức Fisher, là cần nhưng không đủ.

## Sự tồn tại trong trường hợp tổng quát

Với mỗi $t$, có tồn tại một $t$-thiết kế không tầm thường không, tức là một thiết kế không chứa mọi tập con $k$ phần tử? Năm 1987, L. Teirlinck chứng minh rằng câu trả lời là có, với các khối đôi một khác nhau [@teirlinck1987]. Năm 2014, P. Keevash chứng minh rằng với $t$, $k$ và $\lambda$ cố định, các điều kiện chia hết là đủ với mọi $v$ đủ lớn [@keevash2014]. Điều này cho các hệ Steiner với mọi $t$. Chứng minh dùng các lựa chọn ngẫu nhiên và không cho ví dụ nhỏ nào.

Những câu hỏi như vậy thuộc về tập D19 của bộ sách này, tập nghiên cứu các thiết kế và hình học hữu hạn.

Trong Lean, Mathlib có phép đếm bằng hai cách của @thm:asm-lambda-s dưới dạng `Finset.sum_comm`, và hạng của một ma trận là `Matrix.rank`. Mathlib định nghĩa các tập điểm cùng với các khối là `IncidenceSystem`, và các mặt phẳng xạ ảnh là `Configuration.ProjectivePlane`. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy $t$-thiết kế hay bất đẳng thức Fisher ở đó.

Chương này không chứng minh tính duy nhất của các thiết kế Witt, và không tìm các phần tử của các nhóm Mathieu. Chương cũng không xét các thiết kế có khối lặp lại, hay các thiết kế từ những mã không tuyến tính.

## Mặt phẳng trong hình học {#sec:asm-link-g2 link=G2}

Bảy đường thẳng tạo thành [[fano-plane|mặt phẳng Fano]] của G2. Ở đó, nếu một [[finite-projective-plane|mặt phẳng xạ ảnh hữu hạn]] có $m + 1$ điểm trên mỗi đường thẳng thì [[order-of-projective-plane|cấp của mặt phẳng xạ ảnh]] đó bằng $m$. G2 định nghĩa mặt phẳng bằng các tiên đề về điểm và đường thẳng, và định nghĩa của ta như một hệ Steiner suy ra từ các tiên đề đó.

## Khối trong thực nghiệm {#sec:asm-link-p2 link=P2}

Từ “khối” bắt nguồn từ các thí nghiệm, trong đó một khối là một nhóm các đơn vị tương tự nhau, chẳng hạn các mảnh đất của một cánh đồng. Trong [[randomized-block-design|thiết kế khối ngẫu nhiên]] của P2, mỗi khối chứa mỗi nghiệm thức đúng một lần. Một 2-thiết kế với các nghiệm thức là điểm là một phương án cho các khối quá nhỏ để làm được điều đó: mỗi hai nghiệm thức gặp nhau trong cùng một số $\lambda$ khối. Fisher đã chứng minh bất đẳng thức của ông cho các phương án như vậy.

::: check chk:asm-limits
1. Một $S(2, 7, 43)$ sẽ có các tham số $\lambda_1$ và $b$ nào? Bất đẳng thức Fisher có loại trừ nó không?
2. Hai đường thẳng của một mặt phẳng cấp 10 có chung một điểm. Trọng số của tổng các từ của chúng là bao nhiêu?
3. @prop:asm-lam có nói rằng mọi chương trình dùng cho cuộc tìm kiếm đều đúng không?
:::
