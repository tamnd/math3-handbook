---
title: "Từ trò chơi này sang trò chơi kia"
source: content/C9-cryptography/11-post-quantum/05-pqcs-fo.md
source_hash: "043c63d1"
translator: agent
reviewed_by: ""
---

Nhiều hệ mã hóa an toàn trước tấn công chọn bản rõ nhưng không an toàn trước tấn công chọn bản mã. ElGamal là một hệ như vậy (@def:dlgc-elgamal): một thay đổi của bản mã cho một thay đổi đã định trước của thông điệp, như trong chế độ bộ đếm (@prop:symc-malleable). Một cơ chế trao đổi khóa phải chống lại được một kẻ tấn công gửi các bản mã đã bị thay đổi và quan sát câu trả lời. Fujisaki và Okamoto đã đưa ra một phép biến đổi đem lại độ an toàn này cho một lược đồ chỉ có độ an toàn yếu hơn [@fujisakiokamoto2013]. Mục này trình bày một dạng của phép biến đổi, chứng minh của nó trong mô hình tiên tri ngẫu nhiên, và tấn công mà nó ngăn chặn.

## Phép biến đổi

Cho $\mathrm{PKE} = (\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ là một hệ mã hóa khóa công khai (@def:rsac-public-key-encryption) với tập thông điệp $\mathcal{M}$. Ta làm cho các lựa chọn ngẫu nhiên của hệ hiện ra: các lựa chọn đó là các đồng xu $r$ từ một tập hữu hạn $\mathcal{R}$, và $\mathrm{Enc}(pk, m; r)$ là bản mã của $m$ với các đồng xu $r$. Thuật toán $\mathrm{Dec}(sk, c)$ trả về một thông điệp hoặc $\bot$. Hệ mã có thể thỉnh thoảng thất bại, nên ta đo mức độ thường xuyên của việc đó. Với một cặp khóa, đặt
$$ \delta(pk, sk) = \max_{m \in \mathcal{M}} \Pr_{r \leftarrow \mathcal{R}} \big[ \mathrm{Dec}(sk, \mathrm{Enc}(pk, m; r)) \ne m \big] , $$ {#eq:pqcs-failure}
và gọi xác suất thất bại $\delta$ của hệ mã là trung bình của $\delta(pk, sk)$ trên các cặp khóa do $\mathrm{Gen}$ tạo ra. Một hệ mã không bao giờ thất bại, chẳng hạn ElGamal, có $\delta = 0$.

::: definition def:pqcs-fo (Phép biến đổi của Fujisaki và Okamoto)
Cho $\mathrm{PKE}$ như ở trên, cho $\mathcal{K}$ là một tập khóa và $\mathcal{S}$ là một tập hữu hạn, và cho $G \colon \mathcal{M} \to \mathcal{R}$, $H \colon \mathcal{M} \to \mathcal{K}$ và $H' \colon \mathcal{S} \times \{0,1\}^* \to \mathcal{K}$ là các hàm băm. Cơ chế đóng gói khóa $\mathrm{FO}[\mathrm{PKE}]$ (@def:rsac-kem) có ba thuật toán.

1. Sinh khóa: $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$ và $s \leftarrow \mathcal{S}$. Khóa công khai là $pk$, và khóa bí mật là $(sk, pk, s)$.
2. Đóng gói: rút $m \leftarrow \mathcal{M}$, tính $c = \mathrm{Enc}(pk, m; G(m))$ và $K = H(m)$, và trả về $(c, K)$.
3. Mở gói $c$: tính $m' = \mathrm{Dec}(sk, c)$. Nếu $m' \ne \bot$ và $\mathrm{Enc}(pk, m'; G(m')) = c$, trả về $H(m')$. Trong trường hợp còn lại, trả về $H'(s, c)$.

**Phép biến đổi Fujisaki-Okamoto** là ánh xạ biến $\mathrm{PKE}$ thành $\mathrm{FO}[\mathrm{PKE}]$.
:::

Phép biến đổi làm ba việc. Phép biến đổi suy ra các đồng xu từ thông điệp, để $m$ xác định toàn bộ bản mã. Phép biến đổi mã hóa lại khi giải mã, để chỉ có bản mã được tạo trung thực từ chính thông điệp của nó mới qua được. Và phép biến đổi bác bỏ ngầm, tức là không cho biết rằng bản mã đã bị bác bỏ: một bản mã không qua được phép kiểm tra sẽ nhận một khóa $H'(s, c)$ trông giống như mọi khóa khác. @fig:pqcs-fo minh họa hai thuật toán.

::: figure fig:pqcs-fo {fig=c9-pqcs-fo width=1.0}
Cơ chế $\mathrm{FO}[\mathrm{PKE}]$. Bên trái: các đồng xu $r = G(m)$ và khóa $K = H(m)$ đều đến từ thông điệp. Bên phải: lần mã hóa thứ hai (tô bóng) dựng $c'$ từ thông điệp đã giải mã $m'$, và khi không khớp thì khóa là $H'(s, c)$. Nếu $\mathrm{Dec}$ trả về $\bot$, câu trả lời cũng là $H'(s, c)$.
:::

Trong trò chơi chọn bản mã cho một cơ chế, người thách đấu tạo một cặp khóa và tính $(c^*, K_0)$ bằng phép đóng gói. Người thách đấu rút $K_1 \leftarrow \mathcal{K}$ và $b \leftarrow \{0, 1\}$. Kẻ tấn công nhận $pk$, $c^*$ và $K_b$. Kẻ tấn công có thể yêu cầu mở gói mọi $c \ne c^*$, và trả về một bit $b'$. Lợi thế của kẻ tấn công là $\mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) = \lvert \Pr[b' = b] - \frac12 \rvert$, như trong @def:symc-cca. Trong mô hình tiên tri ngẫu nhiên (@def:hmsg-random-oracle), $G$, $H$ và $H'$ là các máy tiên tri ngẫu nhiên, và kẻ tấn công có thể truy vấn chúng.

::: theorem thm:pqcs-fujisaki-okamoto (Độ an toàn của phép biến đổi)
Cho $\mathrm{PKE}$ có xác suất thất bại $\delta$ và một không gian thông điệp với $\lvert \mathcal{M} \rvert \ge 2$, và cho $G$, $H$ và $H'$ là các máy tiên tri ngẫu nhiên. Cho $\mathcal{A}$ là một kẻ tấn công chống lại $\mathrm{FO}[\mathrm{PKE}]$ trong trò chơi chọn bản mã. Giả sử $\mathcal{A}$ hỏi nhiều nhất là $Q_G$, $Q_H$ và $Q_{H'}$ truy vấn tới $G$, $H$ và $H'$, và nhiều nhất là $Q_D$ truy vấn mở gói. Đặt $Q = Q_G + Q_H + Q_D + 1$. Khi đó có một kẻ tấn công $\mathcal{B}$ chống lại $\mathrm{PKE}$ trong trò chơi chọn bản rõ (@def:rsac-pke-security), với thời gian chạy bằng thời gian của $\mathcal{A}$ cộng với $Q_H$ lần mã hóa và công việc cho các bảng của nó, sao cho
$$ \mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) \le 2Q \, \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{B}) + \frac{Q}{\lvert \mathcal{M} \rvert - 1} + 2Q\delta + \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} . $$ {#eq:pqcs-fo-bound}
Vậy giả sử $\mathrm{PKE}$ an toàn trước tấn công chọn bản rõ, $\delta$ không đáng kể, và $\lvert \mathcal{M} \rvert$ và $\lvert \mathcal{S} \rvert$ tăng nhanh hơn mọi đa thức theo $\lambda$. Khi đó $\mathrm{FO}[\mathrm{PKE}]$ an toàn trước tấn công chọn bản mã trong mô hình tiên tri ngẫu nhiên.
:::

::: proof
*Bước 1: tìm thông điệp.* Trong trò chơi một chiều, người thách đấu rút $(pk, sk)$, một thông điệp $m^* \leftarrow \mathcal{M}$ và các đồng xu $r^* \leftarrow \mathcal{R}$, và đưa $pk$ và $c^* = \mathrm{Enc}(pk, m^*; r^*)$ cho một kẻ tấn công $\mathcal{B}_1$. Kẻ tấn công thắng nếu trả về $m^*$, và $\mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1)$ là xác suất thắng. Ta chỉ ra rằng có một kẻ tấn công $\mathcal{B}$ với thời gian xấp xỉ như vậy thỏa mãn
$$ \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1) \le 2 \, \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{B}) + \frac{1}{\lvert \mathcal{M} \rvert - 1} . $$ {#eq:pqcs-ow-cpa}
Kẻ tấn công $\mathcal{B}$ rút hai thông điệp phân biệt $m_0, m_1$ theo phân phối đều, gửi chúng làm cặp của mình, và nhận $c = \mathrm{Enc}(pk, m_b)$. Kẻ tấn công $\mathcal{B}$ chạy $\mathcal{B}_1$ trên $(pk, c)$. Nếu câu trả lời là $m_0$ thì $\mathcal{B}$ trả về 0, nếu câu trả lời là $m_1$ thì $\mathcal{B}$ trả về 1, và trong các trường hợp còn lại $\mathcal{B}$ trả về một bit phân phối đều. Thông điệp $m_b$ có phân phối đều trong $\mathcal{M}$, nên $\mathcal{B}_1$ thấy trò chơi một chiều và trả về $m_b$ với xác suất $\varepsilon = \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1)$. Khi biết $m_b$, thông điệp $m_{1-b}$ có phân phối đều trên $\lvert \mathcal{M} \rvert - 1$ thông điệp còn lại và độc lập với những gì $\mathcal{B}_1$ thấy. Vậy $\mathcal{B}_1$ trả về thông điệp đó với xác suất $\eta \le 1/(\lvert \mathcal{M} \rvert - 1)$. Khi đó $\Pr[b' = b] = \varepsilon + \frac12 (1 - \varepsilon - \eta)$, nên $\Pr[b' = b] - \frac12 = \frac12(\varepsilon - \eta)$, và ta suy ra @eq:pqcs-ow-cpa.

*Bước 2: từng cặp khóa một.* Ký hiệu $\mathrm{PKE}_1(m) = \mathrm{Enc}(pk, m; G(m))$. Cố định một cặp khóa $(pk, sk)$, đặt $\delta_0 = \delta(pk, sk)$, và cho mọi xác suất của các Bước 3 đến 8 là xác suất có điều kiện theo cặp khóa này. Ta chỉ ra
$$ \Big\lvert \Pr[b' = b] - \tfrac12 \Big\rvert \le \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} + 2Q\delta_0 + Q \Pr[\mathcal{B}_1 \text{ thắng}] $$ {#eq:pqcs-fo-one-key}
với một kẻ tấn công một chiều $\mathcal{B}_1$ không phụ thuộc vào cặp khóa. Nếu $\delta_0 = 1$, vế phải ít nhất là $2 > \frac12$, và không có gì phải chứng minh. Vậy cho $\delta_0 < 1$. Khi đó với mỗi $m$, tập $\mathrm{Good}(m)$ các đồng xu $r$ với $\mathrm{Dec}(sk, \mathrm{Enc}(pk, m; r)) = m$ là khác rỗng. Lấy trung bình của @eq:pqcs-fo-one-key trên các cặp khóa, cùng với @eq:pqcs-ow-cpa, ta được @eq:pqcs-fo-bound.

*Bước 3: giá trị ẩn $s$.* Trò chơi $\mathsf{G}_0$ là trò chơi của định lý. Trong $\mathsf{G}_1$, phép mở gói trả về $F(c)$ thay cho $H'(s, c)$, trong đó $F$ là một hàm ngẫu nhiên mới. Cho cả hai trò chơi dùng cùng các lựa chọn ngẫu nhiên, với $H'(s, c) = F(c)$ trong $\mathsf{G}_0$. Khi đó hai trò chơi chỉ khác nhau ở các câu trả lời cho các truy vấn của $\mathcal{A}$ tới $H'$ tại một điểm $(s, c)$. Trong $\mathsf{G}_1$, không có gì mà $\mathcal{A}$ thấy phụ thuộc vào $s$, nên mỗi truy vấn tới $H'$ trúng $s$ với xác suất $1/\lvert \mathcal{S} \rvert$. Theo @lem:secd-difference, các xác suất của $b' = b$ trong $\mathsf{G}_0$ và $\mathsf{G}_1$ chênh nhau không quá $Q_{H'}/\lvert \mathcal{S} \rvert$.

*Bước 4: chỉ dùng đồng xu tốt.* Trong $\mathsf{G}_2$, máy tiên tri $G$ được thay bằng $G'$, định nghĩa như sau. Với mỗi điểm mới $m$, rút $r \leftarrow \mathcal{R}$ và cho $G(m) = r$. Cho $G'(m) = r$ nếu $r \in \mathrm{Good}(m)$, và trong trường hợp còn lại cho $G'(m)$ là một phần tử phân phối đều của $\mathrm{Good}(m)$. Hai trò chơi trùng nhau, trừ khi một điểm $m$ nào đó trong số các điểm mà $G$ được tính nhận phải các đồng xu nằm ngoài $\mathrm{Good}(m)$. Với mỗi điểm mới, việc này có xác suất không vượt quá $\delta_0$, vì các đồng xu của điểm đó được rút sau khi điểm được chọn. Trong $\mathsf{G}_1$, máy tiên tri $G$ được tính tại $m^*$, tại các truy vấn của $\mathcal{A}$, và một lần trong mỗi lần mở gói, tức là tại nhiều nhất là $Q_G + Q_D + 1 \le Q$ điểm. Cái giá không vượt quá $Q\delta_0$.

*Bước 5: mở gói không cần $sk$.* Dưới $G'$, ánh xạ $\mathrm{PKE}_1$ là đơn ánh, vì $\mathrm{Dec}(sk, \mathrm{PKE}_1(m)) = m$ với mọi $m$. Một bản mã $c$ qua được phép kiểm tra đúng khi $c = \mathrm{PKE}_1(m)$ với một $m$ nào đó, và khi đó $m' = m$. Vậy trong $\mathsf{G}_2$, kết quả mở gói của $c$ là $H(m)$ nếu $c = \mathrm{PKE}_1(m)$, và là $F(c)$ nếu $c$ không nằm trong ảnh. Trò chơi $\mathsf{G}_3$ chỉ dùng một hàm ngẫu nhiên $L$ trên các bản mã thay cho cả $H$ và $F$. Trò chơi trả lời $H(m) = L(\mathrm{PKE}_1(m))$, kết quả mở gói của mỗi $c \ne c^*$ là $L(c)$, và $K_0 = L(c^*)$. Vì $\mathrm{PKE}_1$ là đơn ánh, $m \mapsto L(\mathrm{PKE}_1(m))$ là một hàm ngẫu nhiên trên $\mathcal{M}$, và $L$ ở ngoài ảnh là một hàm ngẫu nhiên thứ hai, độc lập với hàm thứ nhất. Vậy $\mathsf{G}_2$ và $\mathsf{G}_3$ cho cùng một phân phối cho mọi thứ mà $\mathcal{A}$ thấy, và $\Pr[b' = b]$ không thay đổi. Trò chơi $\mathsf{G}_3$ không dùng $sk$.

*Bước 6: khóa trở nên độc lập.* Trong $\mathsf{G}_3$, giá trị $L(c^*)$ chỉ đến được $\mathcal{A}$ dưới dạng $K_0$ và dưới dạng câu trả lời cho một truy vấn $H(m^*)$. Lý do là việc mở gói $c^*$ không được phép, và $\mathrm{PKE}_1(m) = c^*$ chỉ khi $m = m^*$. Trong $\mathsf{G}_4$, truy vấn $H(m^*)$ nhận một giá trị mới phân phối đều, và mọi thứ khác giữ nguyên. Hai trò chơi chỉ khác nhau trên biến cố $E$ rằng $\mathcal{A}$ truy vấn $H$ tại $m^*$. Trong $\mathsf{G}_4$, giá trị $L(c^*)$ chỉ được dùng cho $K_0$, nên $K_0$ có phân phối đều và độc lập với mọi thứ khác mà $\mathcal{A}$ thấy, giống như $K_1$. Vậy $\Pr[b' = b] = \frac12$ trong $\mathsf{G}_4$, và @lem:secd-difference cho $\lvert \Pr_3[b' = b] - \frac12 \rvert \le \Pr_4[E]$. Cũng vì lý do đó, ta có thể cho $\mathsf{G}_4$ rút $K_0$ như một khóa mới phân phối đều, độc lập với $L$. Việc này không thay đổi phân phối của những gì $\mathcal{A}$ thấy, và cũng không thay đổi $\Pr_4[E]$.

*Bước 7: trở lại các đồng xu thật.* Trò chơi $\mathsf{G}_5$ là $\mathsf{G}_4$ với $G$ thay cho $G'$. Bây giờ $G$ được tính tại $m^*$, tại các truy vấn của $\mathcal{A}$ tới $G$, và tại mỗi truy vấn tới $H$, tức là tại nhiều nhất là $Q$ điểm. Như ở Bước 4, ta có $\Pr_4[E] \le \Pr_5[E] + Q\delta_0$.

*Bước 8: phép quy dẫn.* Kẻ tấn công $\mathcal{B}_1$ nhận $pk$ và $c^* = \mathrm{Enc}(pk, m^*; r^*)$. Kẻ tấn công này rút $K \leftarrow \mathcal{K}$ và chạy $\mathcal{A}$ trên $(pk, c^*, K)$. Kẻ tấn công $\mathcal{B}_1$ trả lời $G$, $H'$ và $L$ bằng các bảng, trả lời $H(m)$ bằng $L(\mathrm{Enc}(pk, m; G(m)))$, và trả lời mỗi yêu cầu mở gói $c \ne c^*$ bằng $L(c)$. Cuối cùng $\mathcal{B}_1$ trả về một phần tử phân phối đều của danh sách các thông điệp mà $\mathcal{A}$ đã gửi tới $G$ hoặc tới $H$. Gọi $E^*$ là biến cố $\mathcal{A}$ gửi $m^*$ tới $G$ hoặc tới $H$, nên $E \subseteq E^*$. Cho đến khi $E^*$ xảy ra, những gì $\mathcal{A}$ thấy ở đây có cùng phân phối như trong $\mathsf{G}_5$. Trong $\mathsf{G}_5$, giá trị $G(m^*)$ có phân phối đều và chỉ hiện ra trong $c^*$, giống như $r^*$ ở đây, và trong cả hai lần chạy, khóa mà $\mathcal{A}$ nhận có phân phối đều và độc lập với $L$. Vậy $E^*$ có cùng xác suất trong cả hai lần chạy. Danh sách có nhiều nhất là $Q_G + Q_H \le Q$ phần tử, nên $\Pr[\mathcal{B}_1 \text{ thắng}] \ge \Pr_5[E^*]/Q \ge \Pr_5[E]/Q$. Cộng các cái giá của các Bước 3 đến 8, ta được @eq:pqcs-fo-one-key.
:::

Mỗi số hạng của @eq:pqcs-fo-bound trả giá cho một bước. Thừa số $2Q$ đứng trước số hạng thứ nhất là cái giá của phép đoán ở Bước 8 và của Bước 1. Số hạng $Q/(\lvert \mathcal{M} \rvert - 1)$ là lý do tập thông điệp phải lớn. Với ít thông điệp, một kẻ tấn công có thể tìm $m^*$ bằng cách thử tất cả. Số hạng $2Q\delta$ nói rằng mỗi truy vấn tới một máy tiên tri là một cơ hội để tìm một thông điệp có các đồng xu làm cho hệ mã thất bại, nên $\delta$ phải nhỏ hơn rất nhiều so với $1/Q$. Số hạng cuối cùng trả giá cho bí mật $s$ che giấu các lần từ chối.

Câu trả lời $H'(s, c)$ quan trọng ở Bước 5. Ở đó mọi bản mã đều nhận câu trả lời $L(c)$, và phép mô phỏng không cần biết bản mã nào hợp lệ. Một giá trị $\bot$ tường minh sẽ cho kẻ tấn công biết những bản mã nào không qua được phép kiểm tra, và các chứng minh đã biết cho dạng đó đòi hỏi nhiều hơn ở hệ mã hóa [@hhk2017]. Chứng minh ở trên ghép hai bước của chứng minh gồm nhiều phần tách rời của Hofheinz, Hövelmanns và Kiltz thành một chuỗi trò chơi.

FIPS 203 xây dựng cơ chế của mình từ một hệ mã hóa bằng một biến thể của phép biến đổi, và NIST viết rằng cơ chế này “được tin là thỏa mãn cái gọi là độ an toàn IND-CCA2” [@fips203]. Trong biến thể này, chỉ một hàm băm cho cả khóa lẫn các đồng xu, $(K, r) = G(m \,\|\, H(ek))$, trong đó $ek$ là khóa công khai. Phép mở gói giải mã, mã hóa lại với các đồng xu từ $G(m' \,\|\, H(ek))$, và khi không khớp thì trả về $J(z \,\|\, c)$ với một bí mật $z$ gồm 32 byte. Tiêu chuẩn đòi hỏi kết quả của phép so sánh phải được giữ bí mật và không bao giờ được trả về dưới bất kỳ dạng nào.

## Không có lần mã hóa thứ hai

Phép kiểm tra ở bước 3 của @def:pqcs-fo không phải là một chi tiết nhỏ. Gọi $\mathrm{FO}^-[\mathrm{PKE}]$ là cơ chế không có phép kiểm tra đó: phép mở gói trả về $H(\mathrm{Dec}(sk, c))$ với mọi $c$. Với ElGamal, việc này làm mất tất cả.

::: proposition prop:pqcs-reaction-attack (Một tấn công lên cơ chế không có phép kiểm tra)
Cho $\mathrm{PKE}$ là ElGamal trong một nhóm $\mathbb{G}$ có cấp nguyên tố $q$ với phần tử sinh $g$ và khóa công khai $h = g^a$ (@def:dlgc-elgamal). Cho $c^* = (u, v)$ là bản mã thách đấu của $\mathrm{FO}^-[\mathrm{PKE}]$, và đặt $c' = (ug, vh)$. Khi đó $c' \ne c^*$, và $c'$ giải mã ra thông điệp $m^*$ của $c^*$. Vậy máy tiên tri mở gói trả lời $c'$ bằng $H(m^*) = K_0$. Kẻ tấn công hỏi $c'$ và trả về 0 đúng khi câu trả lời bằng $K_b$ có lợi thế $\frac12 - 1/(2\lvert \mathcal{K} \rvert)$. Trong $\mathrm{FO}[\mathrm{PKE}]$, cùng truy vấn đó nhận câu trả lời $H'(s, c')$.
:::

Chứng minh là @exr:pqcs-reaction-attack. Máy tiên tri cho kẻ tấn công biết khóa thật $K_0$, nên kẻ tấn công biết được bit $b$ và khóa mà các bên sẽ dùng. Kẻ tấn công không biết được $a$ hay $m^*$. Cặp $c'$ là bản mã trung thực của $m^*$ với các đồng xu $r + 1$, và phép kiểm tra phát hiện rằng đây không phải là các đồng xu $G(m^*)$.

::: example ex:pqcs-reaction-toy (Tấn công trong nhóm ví dụ xuyên suốt)
Lấy nhóm của Chương 6: $p = 2039$, phần tử sinh $g = 4$ có cấp 1019, khóa bí mật $a = 123$ và khóa công khai $h = 4^{123} \bmod 2039 = 572$. Cho thông điệp là $m^* = 530$ và cho máy tiên tri đưa ra các đồng xu $G(530) = 456$. Khi đó $c^* = (4^{456}, 530 \cdot 572^{456}) = (1777, 930)$. Kẻ tấn công gửi $c' = (1777 \cdot 4, 930 \cdot 572) = (991, 1820)$, với cả hai tích lấy theo môđun 2039. Phép giải mã cho $1820 \cdot 991^{-123} \equiv 530 \pmod{2039}$. Không có phép kiểm tra, câu trả lời là $H(530) = K_0$. Có phép kiểm tra, phép mở gói tính $\mathrm{Enc}(pk, 530; 456) = (1777, 930) \ne (991, 1820)$ và trả về $H'(s, (991, 1820))$, giá trị này không cho biết gì về $K_0$.
:::

Nhóm ở đây có 1019 thông điệp, quá ít so với yêu cầu của @thm:pqcs-fujisaki-okamoto. Ví dụ chỉ minh họa bước mà phép kiểm tra chặn lại. Một nguy cơ thứ hai đến từ các lược đồ thỉnh thoảng thất bại. Nếu bên nhận phản ứng theo một cách quan sát được khi phép giải mã thất bại, mỗi câu trả lời là một bit thông tin, như trong máy tiên tri phần đệm của @sec:symc-cca. Việc một lần giải mã có thất bại hay không phụ thuộc vào khóa bí mật, nên các bit này nói về khóa. Câu trả lời $H'(s, c)$ không cho bit nào như vậy.

::: check chk:pqcs-fo
1. Số hạng nào của @eq:pqcs-fo-bound có mặt vì hệ mã có thể thất bại, và số hạng nào có mặt vì tập thông điệp có thể nhỏ?
2. Trong @ex:pqcs-reaction-toy, giả sử thay vào đó kẻ tấn công gửi $(1777 \cdot 4^2, 930 \cdot 572^2)$. Bản mã này giải mã ra thông điệp nào, và phép mở gói của $\mathrm{FO}[\mathrm{PKE}]$ trả về gì?
3. Cho $\lvert \mathcal{M} \rvert = 2^{256}$ và $Q = 2^{64}$. Số hạng $Q/(\lvert \mathcal{M} \rvert - 1)$ có độ lớn khoảng bao nhiêu?
:::
