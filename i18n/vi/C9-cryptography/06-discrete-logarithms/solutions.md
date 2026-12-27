---
title: "Lời giải"
source: content/C9-cryptography/06-discrete-logarithms/solutions.md
source_hash: "0379ba6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlgc-opening
Alice gửi $A = 4^5 \bmod 2039 = 1024$ và Bob gửi $B = 4^7 \bmod 2039 = 72$. Cả hai đều được khóa $4^{35} \bmod 2039 = 426$. Bây giờ Alice nhận $E = g^e$ thay cho $B$, nên cô giữ $E^a = g^{ea}$. Bob nhận $A$ không bị sửa và giữ $A^b = g^{ab} = 426$. Kẻ tấn công biết $e$ và thấy $A$, nên tính được khóa của Alice là $A^e = g^{ae}$. Với $e = 789$, ta có $E = 1332$ và khóa của Alice là $1332^5 \bmod 2039 = 617$. Khóa của Bob là khóa của một cuộc trao đổi trung thực giữa $A$ và $B$. Kẻ tấn công chỉ biết khóa này nếu giải được bài toán tính toán cho $(A, B)$. Vậy kẻ tấn công đọc và giả mạo được các thông điệp dưới khóa của Alice. Nhưng hai bên giữ hai khóa khác nhau, nên Bob không đọc được những gì Alice gửi, và cuộc tấn công bị lộ. Để không bị phát hiện, kẻ tấn công cũng phải thay $A$, như trong @prop:dlgc-man-in-the-middle.
:::

::: answer chk:dlgc-assumptions
Câu trả lời là “có”. Theo @ex:dlgc-exchange, ta có $572 = 4^{123}$, $1777 = 4^{456}$ và $348 = 4^{123 \cdot 456}$. Mọi phần tử của nhóm mẫu đều là bình phương, nên mọi ký hiệu Legendre của các phần tử này đều bằng $+1$. Ký hiệu của $Z$ không bao giờ bằng $-1$, và các ký hiệu của $X$ và $Y$ không bao giờ cùng bằng $-1$. Vậy điều kiện của bộ phân biệt được thỏa mãn, và bộ phân biệt trả về 1 trên bộ ba này và trên mọi bộ ba khác của nhóm. Lợi thế của bộ phân biệt trong nhóm này bằng 0.
:::

::: answer chk:dlgc-self-reduction
Với $u = v = 0$ và $w = 2$, ta được $X' = X^2 = g^{2a}$, $Y' = Y = g^b$ và $Z' = Z^2 = g^{2ab}$. Vậy $x' = 246$, $y' = 456$ và $z' = 2 \cdot 123 \cdot 456 \bmod 1019 = 112176 \bmod 1019 = 86$. Các phần tử là $X' = 944$, $Y' = 1777$ và $Z' = 803$. Vì $x' y' = 246 \cdot 456 \equiv 86 \pmod{1019}$, độ lệch là $2 \cdot 0 = 0$ và ảnh là một bộ ba Diffie-Hellman, như @eq:dlgc-defect nói.
:::

::: answer chk:dlgc-elgamal
Vì $c_1 = 4 = g^1$, số mũ là $r = 1$. Khi đó $h^r = 572$, và $m = 1144 \cdot 572^{-1} \bmod 2039 = 2$, vì $2 \cdot 572 = 1144$. Với $r = 1$, ai cũng giải mã được, vì $h^r = h$ là công khai. Nếu bên gửi dùng một $r$ cho hai thông điệp $m$ và $m'$, thì $c_2' c_2^{-1} = m' m^{-1}$. Vậy một kẻ nghe lén biết một thông điệp sẽ biết thông điệp kia, và hai thông điệp bằng nhau cho hai bản mã bằng nhau. Theo @prop:rsac-deterministic, điều đó phá trò chơi chọn bản rõ.
:::

::: answer chk:dlgc-cramer-shoup
Phép kiểm tra so sánh $v$ với $u_1^{x_1} u_2^{x_2}$. Với $4 u_2 = 1544$, giá trị đúng trở thành $1016 \cdot 4^{22} \bmod 2039 = 485$, và $v = 1016$ không khớp. Phần $e$ không tham gia phép kiểm tra, nên bản mã có $4 e$ qua được với cùng $v$. Trong chứng minh, tính trung thực là một tính chất của cặp $(u_1, u_2)$. Cặp $(1777, 1544)$ có $\log u_2 = 5 \cdot 456 + 1 \ne 5 \log u_1$, nên bản mã thứ nhất là không trung thực. Bản mã thứ hai giữ cặp trung thực $(1777, 386)$, nên là trung thực.
:::

::: answer chk:dlgc-generic
Cận bằng $(22^2/2 + 1)/1019 = 243/1019 \approx 0.2385$. Với $q = 1048889$, ta được $\sqrt{\pi q/2} \approx 1283.6$.
:::

::: answer chk:dlgc-index-calculus
Vì $360 = 2^3 \cdot 3^2 \cdot 5$, lôgarit của số này là $3 L_2 + 2 L_3 + L_5 = 4032 + 2556 + 664 = 7252 \equiv 1138 \pmod{2038}$. Các lôgarit được xét modulo $2038 = 2 \cdot 1019$. Theo định lý phần dư Trung Hoa, một giá trị modulo 2038 được xác định khi và chỉ khi giá trị đó được xác định modulo 2 và modulo 1019. Nếu các hệ thức có hạng 4 modulo 1019 nhưng có hạng nhỏ hơn modulo 2, thì một số tính chẵn lẻ vẫn còn tự do, và mỗi tính chẵn lẻ tự do để lại hai ứng viên modulo 2038. Trong @ex:dlgc-index-calculus, các phần tử trụ 5, 3 và 1 đều lẻ, nên hạng modulo 2 cũng bằng 4.
:::

::: answer chk:dlgc-quantum
Ở đây $q = 11$ và $x = 3$. Vì $14 \equiv 1 \cdot 3 \pmod{11}$, cặp $(14, 1)$ thuộc $L$, nên là một chu kỳ, và phần 3 cho $x = 14 \cdot 1^{-1} \bmod 11 = 3$. Với $c = 4$, cặp đối ngẫu có $d \equiv -4 \cdot 3 = -12 \equiv 10 \pmod{11}$. Phần 4 cho $x \equiv -10 \cdot 4^{-1} = -10 \cdot 3 = -30 \equiv 3 \pmod{11}$, vì $4 \cdot 3 = 12 \equiv 1$.
:::

## Bài tập

::: solution exr:dlgc-exchange
Trong hệ nhị phân, $456 = 2^8 + 2^7 + 2^6 + 2^3$. Các bình phương $572^{2^i} \bmod 2039$ với $i = 0, \ldots, 8$ là
$$ 572, \ 944, \ 93, \ 493, \ 408, \ 1305, \ 460, \ 1583, \ 1997 . $$
Tích của các số hạng $i = 3, 6, 7, 8$ được tích lũy dần thành $493$, $493 \cdot 460 \bmod 2039 = 451$, rồi $283$, rồi $348$. Việc này tốn 8 phép bình phương và 3 phép nhân, tổng cộng 11 phép.

Trong hệ nhị phân, $123 = 2^6 + 2^5 + 2^4 + 2^3 + 2^1 + 2^0$. Các bình phương $1777^{2^i} \bmod 2039$ với $i = 0, \ldots, 6$ là
$$ 1777, \ 1357, \ 232, \ 810, \ 1581, \ 1786, \ 800 . $$
Tích của các số hạng $i = 0, 1, 3, 4, 5, 6$ được tích lũy dần thành $1777$, $1291$, $1742$, $1452$, $1703$, $348$. Việc này tốn 6 phép bình phương và 5 phép nhân, cũng là 11 phép. Cả hai phép lũy thừa đều cho 348.
:::

::: solution exr:dlgc-decrypt
Lũy thừa là $s = 1777^{123} \bmod 2039 = 348$, theo phép tính thứ hai của @exr:dlgc-exchange. Nghịch đảo của số này là $1623$, vì $348 \cdot 1623 = 564804 = 277 \cdot 2039 + 1$. Thuật toán Euclid mở rộng tìm ra nghịch đảo này. Thông điệp là $930 \cdot 1623 \bmod 2039 = 530$.
:::

::: solution exr:dlgc-parity
Theo @eq:dlgc-legendre-parity, chỉ số của $y$ là chẵn khi và chỉ khi $y^{1019} \equiv 1 \pmod{2039}$, và là lẻ khi $y^{1019} \equiv -1$. Phép bình phương lặp cho $2^{1019} \equiv 1$, $5^{1019} \equiv 1$ và $11^{1019} \equiv 2038 = -1$. Vậy các chỉ số của 2 và 5 là chẵn và chỉ số của 11 là lẻ. Điều này khớp với $L_2 = 1344$ và $L_5 = 664$, hai số chẵn. Chương trình tìm được chỉ số 861 cho 11.
:::

::: solution exr:dlgc-order
Gọi $n$ là số bit của $q$. Phép bình phương lặp tính $y^e$ với $0 \le e < q$ bằng nhiều nhất là $n - 1$ phép bình phương và $n - 1$ phép nhân nữa, tức là bằng $O(n)$ phép toán nhóm.

1. Kẻ tấn công mới nhận $(\mathbb{G}, q, g, X, Y)$ với $X = g^a$ và $Y = g^b$. Kẻ tấn công này chạy $\mathcal{A}$ trên $(\mathbb{G}, q, g, X)$, nhận $a'$, và trả về $Y^{a'}$. Vì $a$ phân phối đều, $X$ phân phối đều trên $\mathbb{G}$, nên $\mathcal{A}$ thấy đúng phân phối đầu vào của trò chơi của chính nó và trả về $a' \equiv a$ với xác suất $\varepsilon = \mathrm{Adv}_{\mathrm{DL}}(\mathcal{A})$. Khi đó $Y^{a'} = g^{ab}$. Vậy lợi thế ít nhất là $\varepsilon$. Lợi thế chỉ lớn hơn do các trường hợp $a' \not\equiv a$ nhưng $b = 0$, và các trường hợp này không gây hại. Thời gian thêm là một phép lũy thừa, tức là $O(n)$ phép toán nhóm.
2. Bộ phân biệt $\mathcal{D}$ nhận $(X, Y, Z)$. Bộ phân biệt chạy $\mathcal{A}$ trên $(\mathbb{G}, q, g, X, Y)$, nhận $Z'$, và trả về 1 nếu $Z' = Z$. Trong thế giới thật, $(X, Y)$ có phân phối của trò chơi tính toán và $Z = g^{ab}$, nên $\mathcal{D}$ trả về 1 khi và chỉ khi $\mathcal{A}$ đúng, với xác suất đúng bằng $\varepsilon$. Trong thế giới ngẫu nhiên, $Z = g^c$, và $c$ phân phối đều và độc lập với $a$, $b$ và các lựa chọn ngẫu nhiên của $\mathcal{A}$. Vậy $Z$ phân phối đều và độc lập với $Z'$, và $\Pr[Z = Z']$ đúng bằng $1/q$. Lợi thế là $\lvert \varepsilon - 1/q \rvert \ge \varepsilon - 1/q$, và chi phí thêm là một phép kiểm tra bằng nhau.
:::

::: solution exr:dlgc-randomize
Viết $X = g^x$, $Y = g^y$, $Z = g^z$ và $d = z - xy$. Theo phép tính trước @eq:dlgc-defect, các ảnh có các số mũ $x' = wx + u$, $y' = y + v$ và $z' = x' y' + wd$.

Giả sử $d = 0$. Khi đó mọi ảnh đều là một bộ ba Diffie-Hellman. Cố định một bộ ba đích $(x_0, y_0, x_0 y_0)$. Các phương trình $wx + u = x_0$ và $y + v = y_0$ có đúng một nghiệm $(u, v) = (x_0 - wx, y_0 - y)$ với mỗi $w$. Vậy đúng $q$ trong số $q^3$ lựa chọn của $(u, v, w)$ cho bộ ba đích, và mỗi bộ ba trong $q^2$ bộ ba Diffie-Hellman có xác suất $q/q^3 = 1/q^2$. Ảnh là một bộ ba Diffie-Hellman phân phối đều.

Giả sử $d \ne 0$. Với $(x', y', z')$ cho trước, các phương trình buộc $w = (z' - x'y') d^{-1}$, rồi $v = y' - y$ và $u = x' - wx$. Ngược lại, các giá trị này cho $(x', y', z')$. Vậy ánh xạ $(u, v, w) \mapsto (x', y', z')$ là một song ánh của $(\mathbb{Z}/q\mathbb{Z})^3$, và một bộ $(u, v, w)$ phân phối đều cho một ảnh phân phối đều. Vì $a \mapsto g^a$ là một song ánh, bộ $(X', Y', Z')$ phân phối đều trên $\mathbb{G}^3$.

Chứng minh dùng giả thiết $q$ nguyên tố ở một chỗ: $d^{-1}$ tồn tại với mọi $d \ne 0$. Ánh xạ cần bảy phép lũy thừa $X^w$, $g^u$, $g^v$, $Z^w$, $Y^u$, $X^{wv}$, $g^{uv}$ và một vài phép nhân, tức là $O(\log q)$ phép toán nhóm.
:::

::: solution exr:dlgc-double
Phần tử $2$ thuộc nhóm mẫu, vì $2^{1019} \equiv 1 \pmod{2039}$. Nhân phần thứ hai với 2: $(1777, 2 \cdot 930 \bmod 2039) = (1777, 1860)$. Nếu $(c_1, c_2) = (g^r, m h^r)$, thì $(c_1, 2 c_2) = (g^r, (2m) h^r)$ mã hóa $2m$. Với $x = 123$, bên nhận được $1860 \cdot 1623 \bmod 2039 = 1060 = 2 \cdot 530$.

Với yêu cầu thứ hai của bài tập, rút một số mới $s \leftarrow \mathbb{Z}/q\mathbb{Z}$ và trả về $(c_1 g^s, c_2 h^s) = (g^{r+s}, m h^{r+s})$. Vì $s$ phân phối đều và độc lập với $r$, số mũ $r + s$ phân phối đều và độc lập với $r$. Vậy cặp mới có đúng phân phối của $\mathrm{Enc}(pk, m)$, và việc này chỉ cần $pk$.
:::

::: solution exr:dlgc-elgamal-bit
Viết $h = g^x$ và $c_1 = g^r$. Theo @eq:dlgc-legendre-parity, ta có $\bigl(\frac{h}{p}\bigr) = (-1)^x$, $\bigl(\frac{c_1}{p}\bigr) = (-1)^r$ và $\bigl(\frac{h^r}{p}\bigr) = (-1)^{xr}$. Vậy ký hiệu của $h^r$ bằng $-1$ khi và chỉ khi các ký hiệu của $h$ và $c_1$ cùng bằng $-1$, và ký hiệu đó tính được từ $pk$ và $c_1$. Ký hiệu có tính nhân, nên
$$ \Bigl( \frac{m}{p} \Bigr) = \Bigl( \frac{c_2}{p} \Bigr) \Bigl( \frac{h^r}{p} \Bigr) . $$
Theo tiêu chuẩn Euler, mỗi ký hiệu là một phép lũy thừa với số mũ $(p-1)/2$, nên ba phép lũy thừa là đủ, với $O(\log p)$ phép nhân.

Kẻ tấn công gửi $m_0 = 1$, có ký hiệu $+1$, và $m_1 = g$, có ký hiệu $-1$ vì $g$ là một căn nguyên thủy. Kẻ tấn công tính ký hiệu của thông điệp trong bản mã thách đấu và trả về $b' = 0$ với $+1$ và $b' = 1$ với $-1$. Kẻ tấn công luôn đúng, nên lợi thế là $\lvert 1 - \frac12 \rvert = \frac12$.
:::

::: solution exr:dlgc-pohlig-hellman
Đặt $h = 1000$. Với phần modulo 32, viết $x \equiv x_0 + 2 x_1 + 4 x_2 + 8 x_3 + 16 x_4$. Phần tử $\gamma = 5^{1008} \bmod 2017 = 2016 = -1$ có cấp 2. Ở bước $i$, nâng $h \cdot 5^{-(\text{các chữ số đã tìm})}$ lên lũy thừa $2016/2^{i+1}$. Kết quả là $1$ với chữ số 0 và $-1$ với chữ số 1:

- $1000^{1008} \equiv -1$, nên $x_0 = 1$;
- $(1000 \cdot 5^{-1})^{504} \equiv 1$, nên $x_1 = 0$;
- $(1000 \cdot 5^{-1})^{252} \equiv -1$, nên $x_2 = 1$;
- $(1000 \cdot 5^{-5})^{126} \equiv -1$, nên $x_3 = 1$;
- $(1000 \cdot 5^{-13})^{63} \equiv -1$, nên $x_4 = 1$.

Vậy $x \equiv 1 + 4 + 8 + 16 = 29 \pmod{32}$.

Với phần modulo 9, phần tử $\gamma = 5^{672} \bmod 2017 = 294$ có cấp 3. Trước hết $1000^{672} \equiv 1$, nên chữ số thứ nhất là 0. Sau đó $1000^{224} \equiv 294 = \gamma^1$, nên chữ số thứ hai là 1, và $x \equiv 3 \pmod 9$.

Với phần modulo 7, phần tử $\gamma = 5^{288} \bmod 2017 = 1879$ có cấp 7, và $1000^{288} \equiv 891 = \gamma^2$. Vậy $x \equiv 2 \pmod 7$.

Ghép các kết quả lại. Trong các số $29, 61, 93, \ldots$, là các số đồng dư với $29$ modulo 32, số đầu tiên đồng dư với $3$ modulo 9 là $93$. Vậy $x \equiv 93 \pmod{288}$. Vì $93 \equiv 2 \pmod 7$, ta được $x \equiv 93 \pmod{2016}$, và quả thật $5^{93} \equiv 1000 \pmod{2017}$.

Ước nguyên tố lớn nhất của $2016$ là 7, nên toàn bộ phép tính lôgarit chỉ tốn vài chục phép toán. Nếu mọi ước nguyên tố của cấp đều nhỏ, chi phí vẫn nhỏ ngay cả khi cấp lớn. Theo @prop:eccr-pohlig-hellman, lôgarit trong một nhóm cyclic bất kỳ chỉ khó bằng lôgarit trong nhóm con có cấp nguyên tố lớn nhất của nhóm đó. Cuộc trao đổi cần một nhóm có cấp có một ước nguyên tố lớn.
:::

::: solution exr:dlgc-index-target
Chương trình cho $1777 \cdot 7^{36} \equiv 972 = 2^2 \cdot 3^5 \pmod{2039}$. Vậy
$$ \log 1777 \equiv 2 L_2 + 5 L_3 - 36 = 2688 + 6390 - 36 = 9042 \equiv 890 \pmod{2038} . $$
Như trong @ex:dlgc-index-calculus, ta có $\log 4 = 650$, và $4^y = 1777$ cho $650 y \equiv 890 \pmod{2038}$. Chia cho 2: $325 y \equiv 445 \pmod{1019}$. Vì $325 \cdot 301 = 97825 = 96 \cdot 1019 + 1$, ta được $y \equiv 445 \cdot 301 \equiv 456 \pmod{1019}$. Đây là số mũ bí mật $b$ của @ex:dlgc-exchange.
:::

::: solution exr:dlgc-safe-prime
1. Nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ là nhóm cyclic cấp $2q$. Một nhóm cyclic có đúng một nhóm con với mỗi cấp chia hết cấp của nhóm. Ánh xạ $y \mapsto y^2$ là một đồng cấu có hạt nhân $\{1, -1\}$, nên ảnh $\mathbb{G}$ của ánh xạ có $2q/2 = q$ phần tử. Vậy $\mathbb{G}$ là nhóm con cấp $q$ duy nhất. Nếu $y = z^2$, thì $y^q = z^{p-1} = 1$ theo định lý Fermat nhỏ. Đa thức $Y^q - 1$ có nhiều nhất là $q$ nghiệm modulo số nguyên tố $p$, và $q$ bình phương đều là nghiệm. Vậy các nghiệm của đa thức này đúng là các bình phương.
2. Vì $q$ lẻ, $(-1)^q = -1 \ne 1$ modulo $p > 2$, nên $-1 \notin \mathbb{G}$ theo phần 1. Với $m \in \{1, \ldots, q\}$, ta có $(m^q)^2 = m^{p-1} = 1$, nên $m^q = \pm 1$, và $(p - m)^q \equiv (-1)^q m^q = -m^q$. Vậy đúng một trong hai số $m^q$ và $(p - m)^q$ bằng 1, và đúng một trong hai số $m$ và $p - m$ thuộc $\mathbb{G}$. Mã hóa $m$ thành $m$ nếu $m^q \equiv 1$, và thành $p - m$ trong trường hợp còn lại. Vì $m \le q$ và $p - m \ge q + 1$, ta giải mã $y$ thành $y$ nếu $y \le q$, và thành $p - y$ nếu $y > q$.
3. Ở đây $q = 1019$. Vì $3^{1019} \equiv 1 \pmod{2039}$, số nguyên 3 được mã hóa thành 3. Vì $7^{1019} \equiv -1$, số nguyên 7 được mã hóa thành $2039 - 7 = 2032$, và $2032^{1019} \equiv 1$.
:::

::: solution exr:dlgc-squares
Gọi $S$ là thuật toán cho bài toán bình phương, và viết $X = g^a$ và $Y = g^b$.

1. Vì $(a + b)^2 - a^2 - b^2 = 2ab$, ba lần gọi cho $W = S(XY)\, S(X)^{-1} S(Y)^{-1} = g^{2ab}$. Vì $q$ lẻ, $2$ có nghịch đảo $(q + 1)/2$ modulo $q$, và $W^{(q+1)/2} = g^{ab}$.
2. Với một phần tử $T = g^t$, rút một số mới $u$ phân phối đều và đặt $S'(T) = S(T g^u)\, T^{-2u}\, g^{-u^2}$. Đầu vào $T g^u$ phân phối đều dù $T$ là gì, nên $S$ thành công trên đầu vào đó với xác suất $\varepsilon$. Khi đó $S(T g^u) = g^{(t + u)^2} = g^{t^2} T^{2u} g^{u^2}$, và $S'(T) = g^{t^2}$. Dùng $S'$ thay cho $S$ trong phần 1. Mỗi lần gọi trong ba lần gọi thất bại với xác suất $1 - \varepsilon$, nên theo cận hợp, cả ba lần cùng thành công với xác suất ít nhất là $1 - 3(1 - \varepsilon) = 3\varepsilon - 2$. Điều này đúng với mọi đầu vào $(X, Y)$.
3. Giả sử thuật toán $\mathcal{C}$ giải bài toán tính toán với lợi thế $\varepsilon$. Với $X = g^a$ cho trước, rút $u$ và $v$ độc lập và phân phối đều, và chạy $\mathcal{C}$ trên $(X g^u, X g^v) = (g^{a+u}, g^{a+v})$. Các số mũ $a + u$ và $a + v$ độc lập và phân phối đều, nên $\mathcal{C}$ thấy đúng phân phối đầu vào của chính nó. Với xác suất $\varepsilon$, thuật toán $\mathcal{C}$ trả về $V = g^{(a+u)(a+v)} = g^{a^2} X^{u+v} g^{uv}$. Trả về $V X^{-(u+v)} g^{-uv} = g^{a^2}$. Cách này thành công với xác suất $\varepsilon$ với mọi $X$.
:::

::: solution exr:dlgc-hashed-elgamal
Rút số mũ $r$ của bản mã thách đấu ngay từ đầu; kẻ tấn công không thấy gì về $r$ trước bản mã thách đấu, nên trò chơi không thay đổi. Đặt $Z^* = g^{xr}$, và xem $H$ như một bảng được điền các xâu mới phân phối đều khi có truy vấn tại một điểm mới.

Trò chơi $G_0$ là trò chơi thật. Khóa là $pk = g^x$. Khi nhận $m_0, m_1$, người thách đấu rút $b$ và gửi $(g^r, H(Z^*) \oplus m_b)$. Máy tiên tri $H$ trả lời mọi truy vấn trước và sau bản mã thách đấu từ bảng của mình.

Trò chơi $G_1$ giống hệt, trừ một điểm: bản mã thách đấu là $(g^r, k \oplus m_b)$ với một xâu mới $k \in \{0,1\}^\ell$ phân phối đều, và một truy vấn tại $Z^*$ nhận một giá trị mới riêng từ bảng, độc lập với $k$.

Gọi $E$ là biến cố $\mathcal{A}$ hỏi $H$ tại $Z^*$, vào một thời điểm bất kỳ. Chạy cả hai trò chơi với cùng $x$, $r$, $b$, các lựa chọn ngẫu nhiên của $\mathcal{A}$ và các giá trị của bảng, và lấy $k$ là giá trị của $H(Z^*)$ trong $G_0$. Cho đến khi $E$ xảy ra, hai trò chơi cho $\mathcal{A}$ thấy cùng các xâu, nên hai trò chơi trùng nhau cho đến $E$, và $E$ có cùng xác suất trong cả hai trò chơi. Theo @lem:secd-difference,
$$ \Bigl\lvert \Pr[b' = b \text{ trong } G_0] - \Pr[b' = b \text{ trong } G_1] \Bigr\rvert \le \Pr[E \text{ trong } G_1] . $$
Trong $G_1$, xâu $k \oplus m_b$ phân phối đều và độc lập với $b$ và với mọi thứ khác mà $\mathcal{A}$ thấy. Vậy $\Pr[b' = b \text{ trong } G_1] = \frac12$, và $\mathrm{Adv}(\mathcal{A}) \le \Pr[E \text{ trong } G_1]$.

Kẻ tấn công $\mathcal{B}$ nhận $(X, Y) = (g^x, g^r)$ với $x, r$ phân phối đều. Kẻ tấn công $\mathcal{B}$ gửi $pk = X$ cho $\mathcal{A}$. Kẻ này giữ bảng riêng cho $H$ và trả lời mọi truy vấn, trước và sau bản mã thách đấu, theo bảng, với các xâu mới phân phối đều cho các điểm mới. Khi nhận $m_0, m_1$, $\mathcal{B}$ rút $b$ và một xâu $k$ phân phối đều, và gửi $(Y, k \oplus m_b)$. Đây đúng là các phân phối của $G_1$: khóa và $c_1$ phân phối đều, bảng là một hàm ngẫu nhiên độc lập, và $k$ độc lập với bảng. Cuối cùng $\mathcal{B}$ trả về một điểm trong số nhiều nhất là $Q$ điểm mà $\mathcal{A}$ đã hỏi, chọn theo phân phối đều. Nếu $E$ xảy ra, thì $Z^* = g^{xr}$ nằm trong số các điểm này, và $\mathcal{B}$ chọn trúng điểm đó với xác suất ít nhất là $1/Q$. Vậy $\mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B}) \ge \Pr[E \text{ trong } G_1]/Q$, và $\mathrm{Adv}(\mathcal{A}) \le Q \cdot \mathrm{Adv}_{\mathrm{CDH}}(\mathcal{B})$. Phần việc thêm của $\mathcal{B}$ là bảng và một lựa chọn ngẫu nhiên.
:::

::: solution exr:dlgc-generic-cdh
Ta đi theo chứng minh của @thm:dlgc-generic-bound. Trong trò chơi $\mathsf{G}_0$, máy tiên tri giữ các cặp $(F_k, s_k)$, trong đó $F_k = a_k + b_k X + c_k Y$, và bắt đầu với ba cặp cho $1$, $X$ và $Y$. Máy tiên tri trả lời một lần gọi có $F = F_i \pm F_j$ bằng xâu cũ $s_k$ nếu $F(x, y) = F_k(x, y)$ với một $k$ nào đó, và bằng một xâu mới chưa dùng trong trường hợp còn lại. Trong trò chơi $\mathsf{G}_1$, phép kiểm tra là $F = F_k$ như các đa thức, và $x$ và $y$ được rút ở cuối. Gọi $E$ là biến cố hai đa thức khác nhau trong danh sách cuối cùng của $\mathsf{G}_1$ có cùng giá trị tại $(x, y)$. Hai trò chơi trùng nhau cho đến $E$. Danh sách có nhiều nhất là $m + 3$ mục, nên có nhiều nhất là $(m + 3)(m + 2)/2$ cặp. Hiệu của hai mục khác nhau là một đa thức khác không có bậc toàn phần không vượt quá 1, và đa thức này triệt tiêu tại điểm phân phối đều $(x, y)$ với xác suất không vượt quá $1/q$. Vậy $\Pr[E] \le (m + 3)(m + 2)/(2q)$.

Bây giờ gọi $s$ là xâu mà thuật toán trả về, và giả sử $E$ không xảy ra, nên hai trò chơi có cùng danh sách và cùng $s$. Có hai trường hợp.

- Xâu $s$ là một $s_k$ nào đó trong danh sách. Trong $\mathsf{G}_0$, xâu này là mã của $F_k(x, y)$, và vì $\sigma$ là đơn ánh, ta có $s = \sigma(xy)$ khi và chỉ khi $F_k(x, y) = xy$. Đa thức $F_k - XY$ khác không và có bậc toàn phần 2. Trong $\mathsf{G}_1$, danh sách và $s$ không phụ thuộc vào $(x, y)$, nên điều này xảy ra với xác suất không vượt quá $2/q$.
- Xâu $s$ không có trong danh sách. Nếu $xy = F_k(x, y)$ với một $k$ nào đó, thì $\sigma(xy) = s_k \ne s$. Trong trường hợp còn lại, $\sigma(xy)$ là một xâu chưa được dùng, và phân phối đều trong số ít nhất là $q - (m + 3)$ xâu như vậy. Vậy $s = \sigma(xy)$ với xác suất không vượt quá $1/(q - m - 3)$.

Gộp lại, xác suất thắng không vượt quá
$$ \frac{(m + 3)(m + 2)}{2q} + \frac{2}{q} + \frac{1}{q - m - 3} . $$
Vậy, như với lôgarit, cần khoảng $\sqrt{q}$ phép toán để có cơ hội đáng kể.
:::

::: solution exr:dlgc-light-fails
Kẻ tấn công gửi hai thông điệp khác nhau $m_0, m_1$ và nhận bản mã thách đấu $(u_1, u_2, e, v)$. Kẻ tấn công truy vấn giải mã của $(u_1, u_2, e g_1, v)$. Bản mã này khác bản mã thách đấu vì $g_1 \ne 1$, nên truy vấn được phép. Cả bốn phần đều thuộc $\mathbb{G}$, và phép kiểm tra $v = u_1^{x_1} u_2^{x_2}$ không nhìn vào $e$, nên truy vấn qua được như bản mã thách đấu. Câu trả lời là $e g_1 (u_1^{z_1} u_2^{z_2})^{-1} = g_1 m_b$. Kẻ tấn công chia cho $g_1$, so sánh với $m_0$ và $m_1$, và luôn đúng. Lợi thế của kẻ tấn công là $\frac12$.

Trong hệ đầy đủ, cùng truy vấn đó có $\alpha' = H^s(u_1, u_2, e g_1)$. Nếu $\alpha' \ne \alpha = H^s(u_1, u_2, e)$, cặp trung thực của bản mã thách đấu cho giá trị kiểm tra
$$ u_1^{x_1 + y_1 \alpha'} u_2^{x_2 + y_2 \alpha'} = c^r d^{r \alpha'} = v \, d^{r(\alpha' - \alpha)} , $$
và giá trị này khác $v$ trừ khi $d^r = 1$, tức là trừ khi $r = 0$ hoặc $d = 1$. Vậy bên nhận từ chối truy vấn, trừ khi xảy ra một biến cố có xác suất không vượt quá $2/q$. Nếu $\alpha' = \alpha$, hai bộ ba là hai đầu vào khác nhau có cùng giá trị băm, nên kẻ tấn công đã tìm được một va chạm của $H^s$.
:::

::: solution exr:dlgc-cramer-shoup-full
Bước 1. Bộ phân biệt $\mathcal{B}_1$ nhận $(X, Y, Z) = (g^w, g^r, Z)$. Bộ phân biệt đặt $g_1 = g$ và $g_2 = X$, rút $x_1, x_2, y_1, y_2, z_1, z_2$ và một khóa băm $s$, và công bố $c$, $d$, $h$ và $s$. Bộ phân biệt biết toàn bộ khóa bí mật, nên trả lời mọi truy vấn, trước và sau bản mã thách đấu, theo quy tắc giải mã. Khi nhận $m_0, m_1$, bộ phân biệt rút $b$ và gửi
$$ (u_1^*, u_2^*, e^*, v^*) = \bigl( Y, \; Z, \; Y^{z_1} Z^{z_2} m_b, \; Y^{x_1 + y_1 \alpha^*} Z^{x_2 + y_2 \alpha^*} \bigr), \qquad \alpha^* = H^s(Y, Z, e^*) . $$
Bộ phân biệt trả về 1 nếu $b' = b$. Trong thế giới thứ nhất, bản mã thách đấu là một bản mã trung thực của $m_b$, nên như trong chứng minh của @thm:dlgc-cramer-shoup, ta có $\mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}_{\mathrm{DDH}}(\mathcal{B}_1) + \lvert P_1 - \frac12 \rvert$, trong đó $P_1$ là xác suất để $b' = b$ trong thế giới thứ hai.

Bước 2. Trong thế giới thứ hai, $Z = g_1^{c'}$ với $c'$ phân phối đều. Gọi $E$ là biến cố $c' = wr$, với $\Pr[E] = 1/q$. Ta gọi một truy vấn là trung thực nếu $\log u_2 = w \log u_1$. Trò chơi 1 là thế giới thứ hai. Trò chơi 2 giống hệt, trừ một điểm: mọi truy vấn không trung thực nhận $\bot$. Gọi $F$ là biến cố có một truy vấn không trung thực qua được phép kiểm tra. Hai trò chơi trùng nhau cho đến $F$.

Cố định $w$, $r$ và $c'$ với $c' \ne wr$; các số này độc lập với sáu số mũ của khóa, với $s$ và với các lựa chọn ngẫu nhiên của $\mathcal{A}$. Trong Trò chơi 2, các câu trả lời trung thực chỉ phụ thuộc vào khóa qua $c$, $d$ và $h$, và bản mã thách đấu thêm $e^*$ và $v^*$. Vậy những gì $\mathcal{A}$ thấy chỉ phụ thuộc vào $(x_1, x_2, y_1, y_2)$ qua các dạng tuyến tính
$$ f_1 = x_1 + w x_2, \quad f_2 = y_1 + w y_2, \quad f_3 = r x_1 + c' x_2 + \alpha^* (r y_1 + c' y_2) , $$
trong đó $f_3 = \log v^*$ chỉ xuất hiện sau bản mã thách đấu. Khi biết những gì $\mathcal{A}$ thấy, bốn số mũ phân phối đều trên tập nghiệm của các phương trình này. Một truy vấn không trung thực với $\log u_1 = t$, $\log u_2 = t_2 \ne wt$ và giá trị băm $\alpha$ qua được khi và chỉ khi $f_4 = t x_1 + t_2 x_2 + \alpha (t y_1 + t_2 y_2)$ bằng $\log v$. Có bốn trường hợp.

- Một truy vấn trước bản mã thách đấu. Các dạng $f_1, f_2, f_4$ độc lập, vì định thức con theo $x_1, x_2, y_1$ là $w t - t_2 \ne 0$. Vậy truy vấn qua được với xác suất $1/q$.
- Một truy vấn sau bản mã thách đấu với $(u_1, u_2, e) = (u_1^*, u_2^*, e^*)$. Khi đó $v \ne v^*$, trong khi giá trị kiểm tra là $v^*$, nên truy vấn không bao giờ qua được.
- Một truy vấn sau bản mã thách đấu với một bộ ba khác và $\alpha = \alpha^*$. Gọi biến cố này là $C$.
- Một truy vấn sau bản mã thách đấu với $\alpha \ne \alpha^*$. Ma trận của $f_1, f_2, f_3, f_4$ có định thức $-(c' - wr)(t_2 - wt)(\alpha - \alpha^*) \ne 0$, nên truy vấn qua được với xác suất $1/q$.

Cận hợp cho $\Pr[F \wedge \text{không có } E] \le \Pr[C \text{ trong Trò chơi 2}] + Q/q$. Kẻ tìm va chạm $\mathcal{B}_2$ nhận $s$, tự rút mọi thứ khác, kể cả $w$, và chạy Trò chơi 2; kẻ này nhận ra được các truy vấn trung thực bằng phép kiểm tra $u_2 = u_1^w$. Khi $C$ xảy ra, kẻ này trả về hai bộ ba có cùng giá trị băm. Vậy $\Pr[C \text{ trong Trò chơi 2}] \le \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2)$.

Bước 3. Trong Trò chơi 2, khi $c' \ne wr$, những gì $\mathcal{A}$ thấy chỉ phụ thuộc vào $(z_1, z_2)$ qua $\eta = z_1 + w z_2$ và $k = r z_1 + c' z_2$, và $e^* = g_1^k m_b$. Như trong chứng minh cho hệ rút gọn, $k$ phân phối đều và độc lập với $\eta$, với các số mũ khác và với $b$. Vậy $e^*$ phân phối đều và độc lập với $b$. Giá trị $v^*$ là một hàm của $e^*$, $s$, $w$, $r$, $c'$ và $x_1, x_2, y_1, y_2$. Vậy phân phối của toàn bộ những gì $\mathcal{A}$ thấy không phụ thuộc vào $b$, và $\Pr[b' = b \wedge \text{không có } E \text{ trong Trò chơi 2}] = \frac12 \Pr[\text{không có } E]$.

Bây giờ ta ghép các bước lại. Tách $\Pr[b' = b \text{ trong Trò chơi 1}]$ theo $E$. Phần có $E$ khác $\frac12 \Pr[E]$ không quá $\frac12 \Pr[E] = 1/(2q)$. Phần không có $E$ khác phần tương ứng trong Trò chơi 2 không quá $\Pr[F \wedge \text{không có } E]$. Vậy
$$ \Bigl\lvert P_1 - \tfrac12 \Bigr\rvert \le \frac{1}{2q} + \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q}{q} \le \mathrm{Adv}_{\mathrm{CR}}(\mathcal{B}_2) + \frac{Q + 1}{q} , $$
và Bước 1 cho cận cần tìm. Cả $\mathcal{B}_1$ và $\mathcal{B}_2$ đều chạy trong thời gian của $\mathcal{A}$ cộng $O(Q)$ phép lũy thừa.
:::

::: solution exr:dlgc-relations
Viết $\ell = \ln p$ và $\ell_2 = \ln \ln p$, vậy $B = e^{(c + o(1)) \sqrt{\ell \ell_2}}$. Khi đó
$$ u = \frac{\ln p}{\ln B} = \frac{1 + o(1)}{c} \sqrt{\ell / \ell_2} , $$
và $u$ tiến ra vô cùng và nhỏ hơn $\ell^{1/2}$ khi $p$ lớn. Vì $\ln u = \frac12 \ell_2 (1 + o(1))$, ta được $u \ln u = \frac{1 + o(1)}{2c} \sqrt{\ell \ell_2}$. Vậy một lũy thừa $r^k \bmod p$ trơn với xác suất $u^{-u(1 + o(1))} = L_p[1/2, 1/(2c)]^{-1}$.

Các hệ thức. Ta cần khoảng $\pi(B) \le B = L_p[1/2, c]$ hệ thức, và mỗi hệ thức cần trung bình $L_p[1/2, 1/(2c)]$ lần thử. Một lần thử là một phép nhân modulo $p$ và một phép kiểm tra tính trơn, nên tốn $L_p[1/2, o(1)]$. Tích là $L_p[1/2, c + 1/(2c)]$.

Đại số tuyến tính. Hệ có $n \approx \pi(B) \le L_p[1/2, c]$ ẩn. Mỗi hệ thức có nhiều nhất là $\log_2 p$ hệ số khác không, nên hệ là thưa, và tốn $n^{2 + o(1)} = L_p[1/2, 2c]$ phép toán modulo $p - 1$.

Tổng chi phí. Chi phí là $L_p[1/2, \max(c + 1/(2c), 2c)]$. Hàm $c + 1/(2c)$ đạt giá trị nhỏ nhất $\sqrt{2}$ tại $c = 1/\sqrt{2}$, và tại đó $2c = \sqrt{2}$ cũng vậy. Với $c < 1/\sqrt{2}$, số hạng thứ nhất lớn hơn $\sqrt{2}$, và với $c > 1/\sqrt{2}$, số hạng thứ hai lớn hơn $\sqrt{2}$. Vậy $c = 1/\sqrt{2}$ là lựa chọn tốt nhất, với tổng chi phí $L_p[1/2, \sqrt{2}]$. Bước cuối, tìm một giá trị trơn $t r^s$, cần $L_p[1/2, 1/(2c)]$ lần thử và tốn ít hơn.

Phép chia thử. Một phép kiểm tra bằng cách chia cho $\pi(B)$ số nguyên tố không vượt quá $B$ tốn $L_p[1/2, c]$ phép toán. Khi đó các hệ thức tốn $L_p[1/2, 2c + 1/(2c)]$, luôn nhiều hơn phần đại số tuyến tính. Giá trị nhỏ nhất của số mũ này đạt tại $c = 1/2$, và tổng chi phí trở thành $L_p[1/2, 2]$. Vậy một phép kiểm tra tính trơn nhanh là quan trọng đối với hằng số. Phương pháp đường cong eliptic của T4 cho một phép kiểm tra như vậy, theo lập luận kinh nghiệm.
:::

::: solution exr:dlgc-compute
Chương trình cho các số đếm sau. Số bước nhảy cho 572 là của cả hai con chuột túi. Giá trị trung bình và số bước lớn nhất được lấy trên các phần tử đích mà bộ tham số thành công.

| $(k, N)$ | Số bước nhảy cho 572 | Tìm được 123 | Số lần thất bại trên 1019 | Số bước nhảy trung bình | Số bước nhảy lớn nhất |
| --- | --- | --- | --- | --- | --- |
| $(5, 20)$ | 215 | có | 0 | 122.7 | 221 |
| $(6, 32)$ | 166 | không | 802 | 56.5 | 80 |
| $(7, 48)$ | 102 | có | 0 | 89.3 | 123 |
| $(8, 64)$ | 77 | có | 2 | 113.8 | 164 |

Các giá trị trung bình là $3.84\sqrt{q}$, $2.80\sqrt{q}$ và $3.57\sqrt{q}$ với ba bộ tham số tốt. Bộ tham số $(6, 32)$ thất bại trên 802 trong số 1019 phần tử đích.

Bước nhảy từ một chỗ chỉ phụ thuộc vào chỗ đó. Vậy đường đi hoang từ một phần tử đích là một dãy cố định, và hai đường đi hoang đã gặp nhau một lần sẽ đi cùng nhau từ đó. Do đó các đường đi của 1019 phần tử đích nhập lại thành một vài đường dài, như các con phố đổ vào một đường cao tốc. Một phần tử đích thất bại khi đường đi của nó vượt qua bẫy mà không đáp xuống chỗ thuần nào, và mọi phần tử đích có đường đi nhập vào một đường cao tốc xấu đều thất bại theo. Với $(6, 32)$, con chuột túi thuần chỉ đi quãng đường 266, với bước nhảy trung bình $8.3$. Chương trình cho thấy cả 802 đường đi thất bại đều đi qua phần tử 1034, rồi 1550 và 1556. Từ đó đường đi chung nhảy qua mọi chỗ của đường đi thuần. Vậy một đường đi kém may mắn quyết định 802 phần tử đích cùng một lúc, và các lần thất bại không phải là các phép thử độc lập. Số lần thất bại trên các phần tử đích không đo khả năng thành công với một phần tử đích. Một lựa chọn mới của các cỡ bước nhảy, như ở bước 9 của @alg:dlgc-kangaroo, cho một tập đường đi mới.
:::

::: solution exr:dlgc-lean
```lean
example {G : Type*} [Group G] (g : G) (a b : ℕ) (h : orderOf g = 1019) :
    g ^ a = g ^ b ↔ a % 1019 = b % 1019 := by
  rw [pow_eq_pow_iff_modEq, h]
  exact Iff.rfl
```
Phép viết lại thứ nhất biến đẳng thức giữa các lũy thừa thành `a ≡ b [MOD orderOf g]`, và phép viết lại thứ hai thay cấp bằng 1019. Quan hệ `Nat.ModEq n a b` được định nghĩa là `a % n = b % n`, nên hai vế là cùng một mệnh đề và `Iff.rfl` đóng mục tiêu.
:::
