---
title: Các tấn công vào logarit rời rạc
source: content/T4-elliptic-curves/07-cryptography/03-eccr-attacks.md
source_hash: "187f5c45"
translator: agent
reviewed_by: ""
---

Bài toán của @def:eccr-dlp khó đến mức nào? Mục này trình bày các phương pháp dùng được trong mọi nhóm, một phương pháp dùng các ước của cấp nhóm, và hai tấn công đặc biệt. Gộp lại, chúng giải thích các cỡ khóa đang được dùng.

## Các phương pháp căn bậc hai

Thử lần lượt $k = 0, 1, 2, \dots$ tốn tới $n$ phép toán nhóm. [[baby-step-giant-step|Phương pháp bước nhỏ bước lớn]] (@alg:ord-bsgs) giảm con số này xuống khoảng $2\sqrt{n}$. Đặt $m = \lceil \sqrt{n} \rceil$. Lưu các bước nhỏ $jG$ với $0 \leq j < m$. Rồi tính các bước lớn $Q - i(mG)$ với $i = 0, 1, \dots$ cho tới khi một trong số chúng là một điểm đã lưu $jG$. Khi đó $Q = (im + j)G$. Mọi $k < n$ đều có dạng $im + j$ với $0 \leq i, j < m$, nên chắc chắn có một lần trùng. Phương pháp này lưu $m$ điểm.

[[pollard-rho|Phương pháp rho của Pollard]] gần như không cần bộ nhớ. Chia các điểm thành ba tập $S_0$, $S_1$, $S_2$ theo số dư của tọa độ $x$ modulo 3. Định nghĩa một bước đi bởi
$$ f(R) = R + G \text{ on } S_0 , \qquad f(R) = 2R \text{ on } S_1 , \qquad f(R) = R + Q \text{ on } S_2 , $$
với $f(O) = G$. Mỗi số hạng của $R_0 = G$, $R_{i+1} = f(R_i)$ có dạng $R_i = a_iG + b_iQ$, với $a_i$, $b_i$ được cập nhật dọc đường. Nhóm là hữu hạn, nên bước đi lặp lại: $R_i = R_j$ với $i < j$. Khi đó $(a_i - a_j)G = (b_j - b_i)Q = k(b_j - b_i)G$, một đồng dư thức cho $k$ modulo $n$. @prop:prt-rho-birthday cho thấy cách phát hiện sự lặp lại mà chỉ cần lưu hai điểm.

::: example ex:eccr-rho (Rho trên đường cong trên $\mathbb{F}_{101}$)
Lấy $G = (8, 4)$ cấp 105 trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, và $Q = (64, 66)$. Bước đi từ $R_0 = G$ có 13 số hạng trước chu trình và một chu trình gồm 15 số hạng (@fig:eccr-rho). Lần lặp lại đầu tiên là $R_{28} = R_{13} = (66, 97)$, với
$$ R_{13} = 37G + 41Q , \qquad R_{28} = 4G + 35Q . $$
Vậy $33G = -6Q$, và $6k \equiv -33 \equiv 72 \pmod{105}$. Ở đây $\gcd(6, 105) = 3$ chia hết 72, nên $2k \equiv 24 \pmod{35}$ và $k \equiv 12 \pmod{35}$. Trong ba ứng viên 12, 47 và 82, một phép kiểm tra cho thấy $47G = Q$.
:::

::: figure fig:eccr-rho {fig=t4-eccr-rho width=0.8}
Bước đi rho của @ex:eccr-rho, xuất phát từ $R_0 = G$. Phần đuôi có 13 điểm $R_0, \dots, R_{12}$, và vòng lặp có 15 điểm $R_{13}, \dots, R_{27}$. Bước tiếp theo quay về $R_{13} = (66, 97)$, khép vòng lặp và cho hình dạng của chữ cái Hy Lạp rho.
:::

Phần đuôi và vòng lặp dài bao nhiêu? Với một bước đi cho bởi một ánh xạ ngẫu nhiên, câu trả lời là khoảng $\sqrt{n}$.

::: theorem thm:eccr-rho-bound (Độ dài của một bước đi ngẫu nhiên)
Cho $S$ là một tập có $n$ phần tử và $x_0 \in S$. Chọn một ánh xạ $f : S \to S$ một cách ngẫu nhiên đều trong số tất cả $n^n$ ánh xạ, và cho $T$ là số các số hạng phân biệt của $x_0, f(x_0), f(f(x_0)), \dots$. Khi đó
$$ \mathbb{E}[T] = \sum_{k=1}^{n} \prod_{i=1}^{k-1} \left(1 - \frac{i}{n}\right) = \sqrt{\frac{\pi n}{2}} + O(1) . $$
:::

Tổng này đến từ sự kiện $k$ số hạng đầu tiên phân biệt với xác suất $\prod_{i<k} (1 - i/n)$, như trong @prop:prt-rho-birthday. Các ánh xạ ngẫu nhiên được trình bày trong [@knuth1997, Section 3.1]. Tổng này là hàm $Q(n)$ của Knuth, và tiệm cận của nó có trong [@knuth1968, Section 1.2.11.3]. Bước đi $f$ của phương pháp rho không phải là một ánh xạ ngẫu nhiên. Thực nghiệm cho thấy các bước đi kiểu này gần với một ánh xạ ngẫu nhiên, dù bước đi ba tập chậm hơn đôi chút. Vậy rho cần khoảng $1.25\sqrt{n}$ bước và bộ nhớ hằng.

## Pohlig và Hellman

Nếu $n$ có các ước nguyên tố nhỏ, bài toán tách thành các bài toán trong các nhóm con cấp nguyên tố [@pohlig1978].

::: proposition prop:eccr-pohlig-hellman (Phép quy về của Pohlig-Hellman)
Cho $G$ có cấp $n$, cho $Q = kG$, và cho $q^e$ là lũy thừa đúng của một số nguyên tố $q$ chia hết $n$. Viết $k \equiv k_0 + k_1q + \dots + k_{e-1}q^{e-1} \pmod{q^e}$ với $0 \leq k_j < q$, và đặt $H = (n/q)G$. Khi đó $H$ có cấp $q$, và với $j = 0, 1, \dots, e - 1$,
$$ \frac{n}{q^{j+1}} \left( Q - (k_0 + k_1q + \dots + k_{j-1}q^{j-1})G \right) = k_jH . $$
Vậy $k \bmod q^e$ suy ra từ $e$ bài toán logarit rời rạc trong $\langle H \rangle$, và $k \bmod n$ suy ra từ các số dư này với mọi $q \mid n$ theo định lý phần dư Trung Hoa.
:::

Chứng minh là @exr:eccr-pohlig-proof. Với các bước nhỏ và bước lớn trong mỗi nhóm con, chi phí là khoảng $\sum e_i (\log_2 n + 2\sqrt{q_i})$ phép toán, lấy trên các lũy thừa nguyên tố $q_i^{e_i}$ của $n$. Bài toán chỉ khó ngang với ước nguyên tố lớn nhất của $n$, nên trong thực tế $n$ là số nguyên tố.

::: example ex:eccr-pohlig (Pohlig-Hellman trong một nhóm cấp 105)
Trên đường cong của @ex:eccr-f101, lấy $Q = (6, 83)$. Ở đây $105 = 3 \cdot 5 \cdot 7$, và mọi số mũ đều bằng 1, nên $(105/q)Q = k_0 (105/q)G$ với $q = 3, 5, 7$.

- $q = 3$: $35G = (28, 93)$ và $35Q = (28, 93)$, nên $k \equiv 1 \pmod 3$.
- $q = 5$: $21G = (46, 76)$ và $21Q = (86, 34) = 2 \cdot 21G$, nên $k \equiv 2 \pmod 5$.
- $q = 7$: $15G = (57, 44)$ và $15Q = (72, 96) = 3 \cdot 15G$, nên $k \equiv 3 \pmod 7$.

Định lý phần dư Trung Hoa cho $k = 52$, và quả thật $52G = (6, 83)$.
:::

## Các đường cong đặc biệt và cỡ khóa

Có hai loại đường cong chịu những tấn công nhanh hơn. Một ánh xạ song tuyến tính, cặp ghép Weil, gửi $\langle G \rangle$ vào nhóm nhân của $\mathbb{F}_{q^r}$, trong đó, với $n$ nguyên tố cùng nhau với $q$, $r$ là số nguyên nhỏ nhất sao cho $n \mid q^r - 1$. Khi $r$ nhỏ, các phương pháp sàng trong $\mathbb{F}_{q^r}^\times$ giải được bài toán; đây là tấn công MOV. Một đường cong siêu kỳ dị trên $\mathbb{F}_p$ với $p \geq 5$ có $p + 1$ điểm (@sec:ecff-supersingular), nên $n \mid p^2 - 1$ và $r \leq 2$. Một đường cong trên $\mathbb{F}_p$ có đúng $p$ điểm được gọi là dị thường, và một phép nâng $p$-adic giải các bài toán logarit rời rạc của nó trong thời gian đa thức. Chẳng hạn, $y^2 = x^3 + x + 1$ có đúng 97 điểm trên $\mathbb{F}_{97}$. Cả hai tấn công đều có trong [@washington2008, Chapter 5], và các đường cong tiêu chuẩn tránh cả hai trường hợp này.

Với nhóm nhân của một trường hữu hạn, phương pháp tính chỉ số ghép các số [[smooth-number|trơn]] thành các logarit rời rạc trong thời gian dưới mũ. Với một đường cong tổng quát trên $\mathbb{F}_p$, chưa có phương pháp nào như vậy được biết [@miller1986]. Vậy các tấn công tốt nhất vào một nhóm đường cong cấp nguyên tố $n$ cần khoảng $\sqrt{n}$ bước, và một đường cong 256 bit cho $2^{128}$ bước.

RSA (@prop:pc-rsa-correct) bị phá bằng cách phân tích $n$ ra thừa số, và sàng trường số phân tích thừa số trong thời gian dưới mũ. Vậy để có cùng khối lượng công việc, một môđun RSA phải dài hơn nhiều so với một đường cong. @fig:eccr-key-sizes so sánh các cỡ khóa trong bảng của NIST.

::: figure fig:eccr-key-sizes {fig=t4-eccr-key-sizes width=0.9}
Cỡ khóa tính bằng bit cho cùng một độ an toàn, trên thang logarit [@barker2020]. Các mức an toàn là 80, 112, 128, 192 và 256 bit. Với các mức đó, một môđun RSA cần 1024, 2048, 3072, 7680 và 15360 bit. Một nhóm đường cong cần ít nhất 160, 224, 256, 384 và 512 bit. Cỡ của đường cong gấp đôi mức an toàn, do rho cần $\sqrt{n}$ bước.
:::

## Chọn một đường cong

Các tấn công cho ta một danh sách phép kiểm tra cho một đường cong trên $\mathbb{F}_p$ và điểm cơ sở $G$ của nó.

1. Đếm số điểm, bằng thuật toán của Schoof hoặc bằng phép nhân phức. Đòi hỏi $\#E(\mathbb{F}_p) = hn$ với $n$ nguyên tố và đối thừa số $h$ nhỏ. Khi đó Pohlig-Hellman không thu được gì, và rho cần khoảng $\sqrt{n}$ bước.
2. Đòi hỏi $n \nmid p^r - 1$ với mọi $r$ nhỏ, để chống tấn công MOV.
3. Đòi hỏi $\#E(\mathbb{F}_p) \neq p$, để chống tấn công vào đường cong dị thường.
4. Lấy $G = hR$ với một điểm $R$, và thử một $R$ khác nếu $G = O$. Khi đó $G$ có cấp $n$, vì $n$ là số nguyên tố.

Đường cong của @ex:eccr-f101 không qua được phép kiểm tra thứ nhất. Cấp $105 = 3 \cdot 5 \cdot 7$ của nó không có ước nguyên tố lớn, và @ex:eccr-pohlig giải các logarit của nó qua ba bài toán nhỏ. P-256 có đối thừa số 1, và Curve25519 có đối thừa số 8 (@sec:eccr-ecdsa).

::: check chk:eccr-attacks
1. Một nhóm đường cong có cấp nguyên tố $n \approx 2^{160}$. Phương pháp bước nhỏ bước lớn cần khoảng bao nhiêu phép toán nhóm và lưu bao nhiêu điểm?
2. Chạy Pohlig-Hellman trên một nhóm cấp $2^{10} \cdot q$, với $q$ nguyên tố. Nó giải bao nhiêu bài toán logarit trong một nhóm cấp 2, và bao nhiêu trong một nhóm cấp $q$?
3. Vì sao một phép kiểm tra như $47G = Q$ kết thúc @ex:eccr-rho?
:::
