---
title: Bài tập
source: content/T4-elliptic-curves/07-cryptography/exercises.md
source_hash: "647446cd"
translator: agent
reviewed_by: ""
---

::: exercise exr:eccr-f5-five {level=1}
Trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, cho $P = (0, 1)$. Hãy tính $2P$, $4P$ và $5P$ bằng phương pháp nhân đôi và cộng, với các công thức của @prop:glaw-formulas.
:::

::: exercise exr:eccr-binary-100 {level=1}
Hãy viết 100 trong hệ nhị phân. Liệt kê các bội của $P$ mà @alg:eccr-double-add đi qua khi tính $100P$, và đếm số phép nhân đôi và phép cộng. So sánh với @prop:eccr-double-add-cost.
:::

::: exercise exr:eccr-toy-exchange {level=1}
Trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, với $G = (0, 1)$, Alice chọn $a = 2$ và Bob chọn $b = 4$. Hãy tìm $A$, $B$ và điểm dùng chung. Nhóm có cấp 9 (@prop:glaw-f5-cyclic).
:::

::: exercise exr:eccr-jacobian {level=1}
Trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, hãy nhân đôi điểm Jacobi $(91 : 1 : 1)$, tức là $2G$, bằng @eq:eccr-jacobian-double. Chuyển kết quả về tọa độ afin và kiểm tra rằng nó là $4G = (21, 30)$.
:::

::: exercise exr:eccr-lean-gcd {level=1 lean=true}
Trong Lean, hãy chứng minh `Nat.gcd 455839 1198 = 599` bằng `norm_num`. Vì sao ước chung lớn nhất này tách được 455839, và nó liên quan thế nào tới bước của @fig:eccr-ecm nơi 599 xuất hiện?
:::

::: exercise exr:eccr-bsgs-101 {level=2}
Trên đường cong của @ex:eccr-f101, hãy giải $Q = kG$ với $Q = (55, 65)$ bằng các bước nhỏ và bước lớn với $m = 11$. Bạn có thể dùng các bước nhỏ $jG$ với $0 \leq j \leq 10$, và $11G = (93, 84)$.
:::

::: exercise exr:eccr-ecm-1715 {level=2}
Hãy phân tích $n = 1715$ ra thừa số bằng ECM với đường cong $y^2 = x^3 + 4x + 1$ và $P = (0, 1)$. Tính $2P$, rồi $3! P = 3(2P)$ và $4! P = 4(3! P)$ bằng phương pháp nhân đôi và cộng modulo $n$, và dừng ở mẫu số đầu tiên không khả nghịch. Rồi giải thích vì sao ước 5 xuất hiện, từ cấp của $P$ modulo 5 và modulo 7.
:::

::: exercise exr:eccr-ladder-cost {level=2}
Cho $n$ có đúng 256 chữ số nhị phân. Hãy đếm số phép toán nhóm của @alg:eccr-ladder, và của @alg:eccr-double-add trong trường hợp tốt nhất, trung bình và xấu nhất. Vì sao các phép toán thêm của thang mua được sự an toàn trước một kẻ tấn công đo thời gian?
:::

::: exercise exr:eccr-nonce-numbers {level=2}
Trong @ex:eccr-ecdsa-small, cùng số dùng một lần $k = 20$ cũng ký $h_2 = 31$. Hãy tính chữ ký $(r, s_2)$. Rồi khôi phục $k$ và $d$ từ hai chữ ký bằng @prop:eccr-nonce-reuse, như một kẻ tấn công sẽ làm.
:::

::: exercise exr:eccr-pohlig-numbers {level=2}
Trên đường cong của @ex:eccr-f101, hãy giải $Q = kG$ với $Q = (64, 66)$ bằng @prop:eccr-pohlig-hellman. Tìm $k$ modulo 3, 5 và 7 từ $35Q$, $21Q$ và $15Q$, rồi kết hợp lại.
:::

::: exercise exr:eccr-running-times {level=2}
NIST ghép các môđun RSA 1024, 2048, 3072, 7680 và 15360 bit với các đường cong 160, 224, 256, 384 và 512 bit [@barker2020]. Hãy tính $\log_2$ của $L_n[1/3, (64/9)^{1/3}]$, bỏ đi $o(1)$, cho các môđun, và $\log_2 \sqrt{n}$ cho các đường cong. Hai cột khớp nhau tới mức nào?
:::

::: exercise exr:eccr-ecm-compute {level=2 compute=true}
Cho $p = 100000000003$ và $q = 999999999989$, hai số nguyên tố có 12 chữ số, và $n = pq$. Hãy chạy ECM với chặn $B = 10^4$ trên các đường cong $y^2 = x^3 + ax + 1$ với $P = (0, 1)$ cho $a = 1, 2, 3, \dots$, đóng vai các đường cong ngẫu nhiên. Bạn thử bao nhiêu đường cong trước khi $n$ bị tách, và tại $k$ nào? Đếm $\#E(\mathbb{F}_p)$ cho đường cong thành công, và giải thích kết quả.
:::

::: exercise exr:eccr-ladder-proof {level=3}
Hãy chứng minh @prop:eccr-ladder-correct.
:::

::: exercise exr:eccr-pohlig-proof {level=3}
Hãy chứng minh @prop:eccr-pohlig-hellman.
:::

::: exercise exr:eccr-ecm-proof {level=3}
Hãy chứng minh @thm:eccr-ecm-works.
:::

::: exercise exr:eccr-ecdsa-proof {level=3}
Hãy chứng minh @prop:eccr-ecdsa-correct.
:::

::: exercise exr:eccr-supersingular {level=4 source=koblitz1987}
Koblitz đề xuất các đường cong trên $\mathbb{F}_{2^m}$ như $y^2 + y = x^3$, và Miller đưa ra cùng đề xuất trên các trường nguyên tố [@koblitz1987; @miller1986]. Cho $m$ lẻ và $q = 2^m$. (a) Chứng minh rằng $x \mapsto x^3$ là một song ánh của $\mathbb{F}_q$. (b) Chứng minh rằng $y^2 + y = c$ có hai nghiệm $y$ khi $\operatorname{Tr}(c) = 0$ và không có nghiệm nào trong trường hợp còn lại, trong đó $\operatorname{Tr}(c) = c + c^2 + c^4 + \dots + c^{2^{m-1}}$. (c) Suy ra $\#E(\mathbb{F}_q) = q + 1$, nên $E$ siêu kỳ dị (@def:ecff-supersingular). (d) Giải thích vì sao tấn công MOV của @sec:eccr-attacks làm cho đường cong này yếu.
:::

::: exercise exr:eccr-ecm-fixed-order {level=4 source=lenstra1987}
Lenstra nhấn mạnh rằng ECM hơn phương pháp $p - 1$ của Pollard vì cấp nhóm thay đổi theo đường cong [@lenstra1987]. (a) Cho $p \equiv 3 \pmod 4$ là một ước nguyên tố của $n$, và chạy ECM chỉ với một đường cong $y^2 = x^3 - x$. Dùng @prop:ecff-x3-minus-x để chứng minh rằng chặn $B$ đủ cho $p$ mỗi khi $p + 1$ chia hết $B!$. (b) Giải thích vì sao ECM với chỉ một đường cong này không tốt hơn một phương pháp có cấp $p + 1$, trong khi các đường cong ngẫu nhiên cho các cấp trải khắp khoảng của @thm:ecff-hasse.
:::
