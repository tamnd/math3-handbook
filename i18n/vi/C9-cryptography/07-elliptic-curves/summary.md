---
title: "Tóm tắt"
source: content/C9-cryptography/07-elliptic-curves/summary.md
source_hash: "fcbbedec"
translator: agent
reviewed_by: ""
---

- Các công thức của luật nhóm không chứa hệ số $b$. Vì vậy, nếu bên nhận nhân khóa của mình với một điểm không nằm trên đường cong đã chọn, thì phép tính diễn ra trên một đường cong khác, và các nhóm nhỏ trên đường cong đó cho khóa modulo các số nguyên tố nhỏ (@prop:eccp-invalid-curve, @alg:eccp-invalid-curve). Bên nhận phải kiểm tra rằng mỗi điểm nằm trên đường cong của mình, khác $O$ và, khi có đối thừa số, có cấp đúng.
- Trên một đường cong Edwards $E_d$ với $d$ không chính phương, chỉ một công thức cộng được mọi cặp điểm, dù hai điểm bằng nhau hay không (@thm:eccp-edwards-complete). Ánh xạ $\psi$ sang dạng Montgomery là một đẳng cấu, và trên dạng đó, tọa độ thứ nhất của $P + Q$, $P - Q$ và $2P$ được suy ra từ tọa độ thứ nhất của $P$, $Q$ và $P - Q$ (@prop:eccp-montgomery-form). Điều này cho thang Montgomery, với cùng các bước cho mọi khóa.
- Một dạng cửa sổ với các chữ số lẻ tiết kiệm các phép cộng (@eq:eccp-wnaf). Trên đường cong $y^2 = x^3 + b$ với $p \equiv 1 \pmod 3$, ánh xạ $\phi(x, y) = (\beta x, y)$ tác động như phép nhân với $\lambda$, và một cơ sở ngắn của dàn $\Lambda$ tách $k$ thành hai nửa có cỡ khoảng $\sqrt{n}$ (@prop:eccp-glv).
- Một đường cong trên $\mathbb{F}_p$ có đúng $p$ điểm là đường cong dị thường. Sau một phép nâng lên $\mathbb{Q}$, ánh xạ $\psi$ từ các điểm vào $\mathbb{F}_p$ là một đồng cấu, và một lôgarit trở thành một phép chia (@thm:eccp-anomalous, @alg:eccp-smart). Chi phí là $O(\log p)$ phép toán modulo $p^2$.
- Cặp ghép Weil cho một đơn ánh từ một nhóm có cấp nguyên tố $n$ vào $\mu_n \subseteq \mathbb{F}_{p^k}^\times$, trong đó $k$ là bậc nhúng (@def:eccp-embedding-degree, @thm:eccp-mov). Với $k$ nhỏ, lôgarit trên đường cong trở thành một lôgarit trong một trường hữu hạn, nơi phương pháp tính chỉ số hoạt động (@alg:eccp-mov). Các đường cong siêu kỳ dị có $k = 2$ (@prop:eccp-supersingular-degree), và một đường cong ngẫu nhiên thường có $k$ lớn (@fig:eccp-degrees).
- Một ánh xạ biến dạng biến $e_n$ thành một cặp ghép đối xứng $\hat{e}$ trên một nhóm với $\hat{e}(P, P) \ne 1$ (@def:eccp-distortion, @prop:eccp-modified-pairing). Với cặp ghép này, bài toán Diffie-Hellman quyết định là dễ, nhưng bài toán song tuyến tính có thể vẫn khó (@def:eccp-bdh). Ba bên thống nhất một khóa trong một vòng (@prop:eccp-joux).
- Trong hệ mã hóa của Boneh và Franklin, một cái tên là một khóa công khai, và một cơ quan cấp khóa đưa ra khóa bí mật $sQ_{id}$ (@def:eccp-ibe, @eq:eccp-bf). Trong mô hình tiên tri ngẫu nhiên, hệ mã hóa an toàn trước tấn công chọn bản rõ nếu giả thiết song tuyến tính đúng, với sự mất mát một thừa số $e(q_E + 1)q_H$ (@thm:eccp-boneh-franklin). Các cặp ghép thực tế dùng các đường cong có bậc nhúng nhỏ và một nhóm con có cấp nguyên tố lớn, chẳng hạn BLS12-381 với $k = 12$ (@eq:eccp-bls12).
- Các đường đi gồm các đẳng giống bậc 2 trên các đường cong siêu kỳ dị cho một hàm băm, và một va chạm cho một tự đồng cấu của đường cong xuất phát không phải là một số nguyên (@alg:eccp-cgl, @prop:eccp-cgl). SIDH đã công bố ảnh của các điểm xoắn, và tấn công năm 2022 đã dùng các ảnh này để khôi phục số bí mật. CSIDH và SQIsign không công bố điểm nào như vậy, và tính đến năm 2026, độ khó của các bài toán của hai hệ này là một giả thiết.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E'$, $b'$ | một đường cong $y^2 = x^3 + ax + b'$ chỉ khác $E$ ở hệ số $b$ | @sec:eccp-opening |
| $E_d$ | đường cong Edwards $x^2 + y^2 = 1 + dx^2y^2$ | @sec:eccp-edwards |
| $M_{A,B}$ | đường cong Montgomery $Bv^2 = u^3 + Au^2 + u$ | @sec:eccp-edwards |
| $u(P)$ | tọa độ thứ nhất của một điểm $P \ne O$ của một đường cong Montgomery | @sec:eccp-edwards |
| $(X : Z)$ | tọa độ thứ nhất xạ ảnh của thang | @sec:eccp-edwards |
| $n \operatorname{mods} 2^w$ | số dư của $n$ modulo $2^w$ trong $(-2^{w-1}, 2^{w-1})$ | @sec:eccp-endomorphisms |
| $\beta$ | một phần tử cấp 3 trong $\mathbb{F}_p$ | @sec:eccp-endomorphisms |
| $\phi$ | tự đồng cấu $(x, y) \mapsto (\beta x, y)$ của $y^2 = x^3 + b$, và trong Mục 7.6 là ánh xạ biến dạng $(x, y) \mapsto (-x, iy)$ của $y^2 = x^3 + x$ | @sec:eccp-endomorphisms |
| $\Lambda$ | dàn các cặp $(a, b)$ với $a + b\lambda \equiv 0 \pmod n$ | @sec:eccp-endomorphisms |
| $\tilde{E}$, $\tilde{P}$ | một đường cong trên $\mathbb{F}_p$ và một điểm trên đường cong đó, với các phép nâng $E$ và $P$ trên $\mathbb{Q}$ | @sec:eccp-anomalous |
| $E(p)$ | hạt nhân của phép rút gọn modulo $p$ của một đường cong $E$ trên $\mathbb{Q}$ | @sec:eccp-anomalous |
| $t$ | tham số $x/y$ của một điểm thuộc hạt nhân của phép rút gọn | @sec:eccp-anomalous |
| $\psi_P$ | giá trị $(t(pP)/p) \bmod p$ mà thuật toán tính | @sec:eccp-anomalous |
| $k$ | bậc nhúng của một đường cong đối với một số nguyên tố $n$ | @sec:eccp-mov |
| $e_n$ | cặp ghép Weil trên $E[n]$ | @sec:eccp-mov |
| $\mu_n$ | nhóm các căn bậc $n$ của 1 | @sec:eccp-mov |
| $\hat{e}$ | cặp ghép biến đổi $e_n(Q, \phi(R))$ | @sec:eccp-pairings |
| $\mathbb{G}$ | nhóm có cấp nguyên tố $q$ của một thuật toán sinh nhóm có cặp ghép, viết theo lối cộng | @sec:eccp-pairings |
| $\mathbb{G}_T$ | nhóm đích của một cặp ghép, viết theo lối nhân | @sec:eccp-pairings |
| $\mathrm{Adv}_{\mathrm{BDH}}$ | lợi thế của một thuật toán cho bài toán Diffie-Hellman song tuyến tính | @sec:eccp-pairings |
| $s$ | khóa chủ của cơ quan cấp khóa trong mã hóa dựa trên định danh | @sec:eccp-ibe |
| $P_{pub}$ | điểm công khai $sP$ của cơ quan cấp khóa | @sec:eccp-ibe |
| $H_1$ | hàm băm từ các xâu vào các điểm trong hệ mã hóa của Boneh và Franklin | @sec:eccp-ibe |
| $Q_{id}$ | điểm $H_1(id)$ của một định danh | @sec:eccp-ibe |
| $d_{id}$ | khóa bí mật $sQ_{id}$ của một định danh | @sec:eccp-ibe |
| $q_E$ | số yêu cầu cấp khóa của một kẻ tấn công | @sec:eccp-ibe |
| $q_H$ | số lần một kẻ tấn công hỏi $H_2$ | @sec:eccp-ibe |
| $\chi$ | tham số của một đường cong thuộc họ BLS12 | @sec:eccp-ibe |
| $r$ | cấp nguyên tố của nhóm con lớn của một đường cong thuộc họ BLS12 | @sec:eccp-ibe |
| $h$ | đối thừa số của một đường cong thuộc họ BLS12 | @sec:eccp-ibe |
| $j(E)$ | bất biến $j$ của một đường cong, kết quả của hàm băm | @sec:eccp-isogenies |
| $\ell_A^{e_A}$, $\ell_B^{e_B}$ | bậc của các đẳng giống bí mật trong SIDH | @sec:eccp-isogenies |
