---
title: "Diffie-Hellman và lôgarit rời rạc"
source: content/C9-cryptography/06-discrete-logarithms/index.md
source_hash: "ac2d95f1"
translator: agent
reviewed_by: ""
---

Alice và Bob nói chuyện qua một đường truyền mà ai cũng nghe được. Alice gửi $4^{123} \bmod 2039 = 572$, Bob gửi $4^{456} \bmod 2039 = 1777$, và cả hai tính ra cùng một số $348$. Một kẻ nghe lén thấy $572$ và $1777$ nhưng không thấy $348$. T1 đã dạy cuộc trao đổi này như một tính chất của lũy thừa. Nhưng chính xác thì điều gì trong cuộc trao đổi là an toàn? Kẻ nghe lén không được tìm ra $348$, và việc tìm ra $348$ chỉ khó nếu các số mũ khó tìm. Một người sửa được các thông điệp, chứ không chỉ đọc chúng, thì thu được nhiều hơn hẳn. @fig:dlgc-middle cho thấy một kẻ tấn công dùng chung một khóa với Alice và một khóa khác với Bob, và không ai trong hai người thấy điều gì sai.

::: figure fig:dlgc-middle {fig=c9-dlgc-middle width=1.0}
Cuộc trao đổi của @sec:dlgc-opening với một kẻ tấn công đứng giữa hai bên, trong nhóm các bình phương modulo 2039 với $g = 4$. Alice gửi $4^{123} = 572$ và Bob gửi $4^{456} = 1777$. Kẻ tấn công giữ lại cả hai giá trị và gửi $4^{789} = 1332$ cho mỗi bên. Alice tính ra khóa 386, Bob tính ra khóa 360, và kẻ tấn công tính được cả hai khóa. Alice và Bob tin rằng họ dùng chung khóa 348.
:::

Chương này biến cuộc trao đổi thành ba bài toán chính xác và xây dựng phép mã hóa trên ba bài toán đó. Chương chứng minh rằng bài toán quyết định khó như nhau trong trường hợp trung bình và trong trường hợp xấu nhất. Chương chứng minh rằng mã hóa ElGamal an toàn khi và chỉ khi bài toán đó khó, và một hệ mã hóa của Cramer và Shoup chống được một kẻ tấn công có máy tiên tri giải mã. Sau đó chương chuyển sang các tấn công. Một thuật toán chỉ dùng phép toán nhóm cần khoảng $\sqrt{q}$ phép toán trong một nhóm cấp nguyên tố $q$, và phương pháp rho cùng các con chuột túi đạt tới cận này. Phương pháp tính chỉ số làm tốt hơn trong $(\mathbb{Z}/p\mathbb{Z})^\times$, và vì vậy các nhóm này cần những số lớn hơn nhiều so với các đường cong eliptic. Một máy tính lượng tử sẽ tìm được mọi lôgarit này.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các số của một cuộc trao đổi khóa Diffie-Hellman, và chỉ ra cách một kẻ tấn công đứng giữa hai bên dùng chung một khóa với mỗi bên;
- phát biểu bài toán lôgarit rời rạc, bài toán Diffie-Hellman tính toán và bài toán Diffie-Hellman quyết định, sắp thứ tự ba bài toán này bằng các phép quy dẫn, và chỉ ra rằng bài toán quyết định dễ trong nhóm đầy đủ $(\mathbb{Z}/p\mathbb{Z})^\times$;
- ngẫu nhiên hóa một bộ ba phần tử của nhóm, và biến một bộ phân biệt dùng được trong trường hợp trung bình thành một bộ phân biệt dùng được trên mọi đầu vào;
- mã hóa và giải mã với ElGamal, chứng minh độ an toàn của ElGamal trước tấn công chọn bản rõ từ giả thiết quyết định, và biến một bản mã thành một bản mã của một văn bản khác;
- giải thích vì sao hệ mã hóa của Cramer và Shoup chống được các truy vấn giải mã, và theo dõi các trò chơi trong chứng minh độ an toàn của hệ này;
- chạy phương pháp bước nhỏ bước lớn, phương pháp rho và phương pháp chuột túi, và chứng minh rằng mọi thuật toán tổng quát cần khoảng $\sqrt{q}$ phép toán nhóm;
- tìm lôgarit modulo một số nguyên tố bằng phương pháp tính chỉ số với một cơ sở nhân tử nhỏ, và giải thích vì sao một số nguyên tố dùng chung là một mối nguy;
- mô tả dàn chu kỳ của lôgarit rời rạc, và nói một máy tính lượng tử sẽ thay đổi điều gì.

## Kiến thức cần có

Từ T1 bạn cần [[discrete-logarithm|chỉ số]] của một số theo một [[primitive-root|căn nguyên thủy]] (@def:ord-index, @def:ord-primitive-root, @thm:ord-primitive-p), [[legendre-symbol|ký hiệu Legendre]] (@def:qres-legendre) cùng tiêu chuẩn Euler (@thm:qres-euler-criterion), phương pháp bước nhỏ bước lớn (@alg:ord-bsgs), phương pháp rho (@alg:prt-pollard-rho) và [[diffie-hellman|trao đổi khóa Diffie-Hellman]]. Từ T4 bạn cần lôgarit rời rạc trên một đường cong (@def:eccr-dlp), cận cho phương pháp rho (@thm:eccr-rho-bound) và phương pháp của Pohlig và Hellman (@prop:eccr-pohlig-hellman). Từ A3 bạn cần các [[cyclic-group|nhóm cyclic]] (@def:cos-cyclic) và định lý Lagrange (@thm:cos-lagrange, @cor:cos-prime-order). Từ P1 bạn cần bất đẳng thức Hoeffding (@thm:hoeffding). Từ tập này bạn cần các trò chơi và các phép quy dẫn (@def:secd-game, @lem:secd-difference, @def:secd-reduction), cùng độ an toàn trước tấn công chọn bản rõ và trước tấn công chọn bản mã (@def:symc-cpa, @def:symc-cca). Bạn cũng cần tính kháng va chạm (@def:hmsg-collision-resistant), mô hình tiên tri ngẫu nhiên (@def:hmsg-random-oracle), và mã hóa khóa công khai cùng trò chơi an toàn của mã hóa khóa công khai (@def:rsac-public-key-encryption, @def:rsac-pke-security).

Trong chương này, $p$ là một số nguyên tố, $\mathbb{G}$ là một nhóm cyclic cấp nguyên tố $q$ với một phần tử sinh $g$, và ta viết phép toán nhóm dưới dạng tích. Nhóm mẫu là nhóm các bình phương modulo $P = 2039 = 2 \cdot 1019 + 1$, với $g = 4$ có cấp $q = 1019$.
