---
title: "Phân tích ra thừa số khó đến mức nào?"
source: content/C9-cryptography/05-rsa-encryption/08-rsac-factoring.md
source_hash: "80ebf6b9"
translator: agent
reviewed_by: ""
---

Mọi cuộc tấn công trong chương này cho đến giờ đều dùng một sai lầm: một số mũ nhỏ, một phần đệm bị thiếu, một số $d$ bị lộ. Khi không có sai lầm nào, cuộc tấn công tốt nhất đã biết nhằm vào RSA là phân tích $N$. Mục này trình bày ý tưởng chính của các phương pháp hiện đại trên một số nhỏ và phát biểu chi phí của chúng. Mục này nêu kích thước của các số đã được phân tích, và kết thúc bằng phép quy dẫn mà một máy tính lượng tử sẽ dùng.

## Bình phương từ các số trơn

@sec:rsac-assumption và @sec:rsac-rabin đã dùng nhiều lần một sự kiện: nếu $X^2 \equiv Y^2 \pmod N$ và $X \not\equiv \pm Y$, thì $\gcd(X - Y, N)$ là một ước thực sự của $N$. Các phương pháp sàng tạo ra một cặp như vậy từ nhiều mảnh nhỏ. Một số là $B$-trơn nếu mọi ước nguyên tố của số đó đều không vượt quá $B$. Với $x$ lớn hơn $\sqrt N$ một chút, số $Q(x) = x^2 - N$ là nhỏ, khoảng $2(x - \sqrt N)\sqrt N$, và các số nhỏ thường là số trơn. Mỗi giá trị trơn là một hệ thức $x^2 \equiv Q(x) \pmod N$ mà vế phải có dạng phân tích ra thừa số đã biết.

Viết các số mũ của một hệ thức trên các số nguyên tố $p_1, \ldots, p_k$ không vượt quá $B$ thành một vectơ theo môđun 2. Nếu các vectơ của một số hệ thức có tổng bằng không theo môđun 2, thì tích các giá trị $Q(x)$ của chúng có mọi số mũ đều chẵn, nên tích này là một bình phương $Y^2$. Gọi $X$ là tích các số $x$ của các hệ thức đó, ta có
$$ X^2 = \prod x^2 \equiv \prod Q(x) = Y^2 \pmod N . $$ {#eq:rsac-sieve-square}
Một tập hệ thức như vậy tồn tại ngay khi có $k + 1$ hệ thức, vì $k + 1$ vectơ trong $\mathbb{F}_2^k$ là phụ thuộc tuyến tính, và phép khử Gauss tìm ra tập đó.

Một số nguyên tố $p \le B$ chia hết $N$ sẽ cho ngay một nhân tử, nên giả sử không có số nguyên tố nào như vậy. Khi đó chỉ những số nguyên tố $p$ với $p = 2$ hoặc $(N/p) = 1$ mới có thể chia hết một giá trị $Q(x)$, vì $p \mid x^2 - N$ làm cho $N$ là một bình phương theo môđun $p$. Các số nguyên tố này tạo thành cơ sở nhân tử. Với một số $p$ lẻ như vậy, đồng dư thức $x^2 \equiv N \pmod p$ có hai nghiệm, và $p \mid Q(x)$ khi và chỉ khi $x$ đồng dư với một trong hai nghiệm đó. Vậy các bội của $p$ trong số các giá trị nằm trên hai cấp số cộng có công sai $p$, và thuật toán chỉ đi qua các giá trị đó. Đây là phép sàng.

::: algorithm alg:rsac-quadratic-sieve (Sàng bậc hai)
1. đầu vào: một cận $B$, một độ dài $z$, và một hợp số lẻ $N$ không phải là lũy thừa của một số nguyên tố, và mọi ước nguyên tố của $N$ đều lớn hơn $B$
2. đặt $s := \lfloor \sqrt N \rfloor$; với $x = s + 1, \ldots, s + z$, đặt $v[x] := x^2 - N$
3. cơ sở nhân tử: các số nguyên tố $p \le B$ với $p = 2$ hoặc $(N/p) = 1$
4. với mỗi $p$ trong cơ sở nhân tử và mỗi nghiệm $t$ của $x^2 \equiv N \pmod p$:
5. $\quad$ với mỗi $x \equiv t \pmod p$ trong khoảng: chia $v[x]$ cho $p$ nhiều lần nhất có thể, và ghi lại số mũ
6. các hệ thức: các số $x$ có $v[x] = 1$, cùng với các vectơ số mũ theo môđun 2 của chúng
7. tìm bằng phép khử Gauss trên $\mathbb{F}_2$ một tập khác rỗng $S$ gồm các hệ thức có tổng các vectơ bằng không
8. đặt $X := \prod_{x \in S} x \bmod N$ và $Y := \sqrt{\prod_{x \in S} Q(x)} \bmod N$
9. nếu $X \not\equiv \pm Y \pmod N$: trả về $\gcd(X - Y, N)$; trong trường hợp ngược lại, thử một tập $S$ khác, hoặc một số $z$ lớn hơn
:::

Theo sự kiện ở trên, mọi kết quả trả về đều đúng. Phần còn lại chưa được chứng minh. Không có định lý nào nói rằng khoảng đã chọn chứa đủ hệ thức, hay một tập $S$ cho $X \not\equiv \pm Y$. Với các hệ thức ngẫu nhiên, Shoup chứng minh rằng một tập cho một nhân tử với xác suất ít nhất là $\frac12$ [@shoup2008, Bổ đề 15.5]. Trong thực tế, phép sàng cũng chạy tốt [@shoup2008, Mục 15.4.2]. **Sàng bậc hai** là @alg:rsac-quadratic-sieve: phân tích ra thừa số bằng các giá trị trơn của $x^2 - N$ gần $\sqrt N$, tìm bằng một phép sàng và ghép lại bằng đại số tuyến tính theo môđun 2. Pomerance đưa ra phương pháp này [@shoup2008, Mục 15.5], và bài tường thuật của chính ông về các phương pháp sàng là [@pomerance1996].

::: example ex:rsac-sieve (Sàng trên 1005799)
Lấy $N = 1005799$, $B = 11$ và $s = 1002$. Với mỗi số $p = 3, 5, 7, 11$, ký hiệu $(N/p)$ bằng 1, nên cơ sở nhân tử là $\{2, 3, 5, 7, 11\}$. Các giá trị với $x = 1003, \ldots, 1022$ chứa ba số trơn:
$$ Q(1003) = 210 = 2 \cdot 3 \cdot 5 \cdot 7, \quad Q(1006) = 6237 = 3^4 \cdot 7 \cdot 11, \quad Q(1007) = 8250 = 2 \cdot 3 \cdot 5^3 \cdot 11 . $$ {#eq:rsac-sieve-relations}
Các vectơ theo môđun 2 của chúng trên $(2, 3, 5, 7, 11)$ là $(1,1,1,1,0)$, $(0,0,0,1,1)$ và $(1,1,1,0,1)$, và ba vectơ này có tổng bằng không. Tích là $2^2 \cdot 3^6 \cdot 5^4 \cdot 7^2 \cdot 11^2 = 103950^2$. Vậy $Y = 103950$ và $X = 1003 \cdot 1006 \cdot 1007 \bmod N = 224136$. Khi đó $\gcd(X - Y, N) = \gcd(120186, N) = 607$ và $N = 607 \cdot 1657$. Một giá trị như $Q(1013) = 20370 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 97$ không phải là một hệ thức, vì có số nguyên tố 97. @fig:rsac-sieve cho thấy các giá trị và các số mũ.
:::

::: figure fig:rsac-sieve {fig=c9-rsac-sieve width=0.9}
Bên trái: các giá trị $Q(x) = x^2 - 1005799$ với $x = 1003, \ldots, 1022$, trên một thang lôgarit. Ba giá trị 11-trơn, tại 1003, 1006 và 1007, được đánh dấu. Bên phải: các số mũ của ba giá trị này trên cơ sở nhân tử $2, 3, 5, 7, 11$, với các số lẻ được tô màu. Mỗi cột có một số chẵn ô được tô màu, nên tích của ba giá trị là một bình phương.
:::

## Chi phí

Đặt $L(N) = \exp\left(\sqrt{\ln N \, \ln \ln N}\right)$. Với cận $B = L(N)^{1/2}$ và một phương pháp đại số tuyến tính cho ma trận thưa, thời gian chạy theo lập luận kinh nghiệm (heuristic) của sàng bậc hai là $L(N)^{1 + o(1)}$ [@shoup2008, Mục 15.4.2]. Hàm này tăng nhanh hơn mọi lũy thừa của $\ln N$ và chậm hơn mọi lũy thừa của $N$. Sàng trường số làm cùng công việc đó trong các vành số nguyên đại số, và thời gian theo lập luận kinh nghiệm của nó là
$$ \exp\left( (c + o(1)) (\ln N)^{1/3} (\ln \ln N)^{2/3} \right) $$ {#eq:rsac-nfs-cost}
với một hằng số $c$. Cuốn sách năm 2008 của Shoup cho $c = 1.902$ với một biến thể do Coppersmith đưa ra, và gọi sàng trường số là phương pháp nhanh nhất đã biết về mặt tiệm cận [@shoup2008, Mục 15.5]. Mọi báo cáo dưới đây về các số trên 700 bit đã được phân tích đều dùng phương pháp này.

Danh sách dưới đây nêu các số thử thách RSA mà ta dùng làm điểm dữ liệu. Mỗi số có một bài báo đã qua bình duyệt.

- Số RSA-129, có 426 bit, được phân tích vào tháng 4 năm 1994 [@atkins1995].
- Số RSA-768, có 768 bit, được phân tích ngày 12 tháng 12 năm 2009 [@kleinjung2010].
- Số RSA-240, có 795 bit, được phân tích vào tháng 11 năm 2019, và số RSA-250, có 829 bit, vào tháng 2 năm 2020 [@boudot2020]. Số thứ hai là kỷ lục vào năm 2020.

@fig:rsac-records cho thấy danh sách này theo năm. Lời khuyên về kích thước khóa không dựa vào một danh sách như vậy mà dựa vào các tiêu chuẩn: tiêu chuẩn chữ ký FIPS 186-5 đòi hỏi các môđun RSA có ít nhất là 2048 bit [@fips1865].

::: figure fig:rsac-records {fig=c9-rsac-records width=0.9}
Độ dài bit của các số thử thách RSA trong danh sách ở trên, theo năm chúng được phân tích. Đường nét đứt là môđun nhỏ nhất mà FIPS 186-5 cho phép, 2048 bit. Chương trình đọc một bảng có ghi nguồn cho mỗi điểm.
:::

## Cấp cho các nhân tử

Thuật toán lượng tử của Shor không dùng phép sàng. Thuật toán này tìm cấp của một phần tử khả nghịch, và một lập luận cổ điển biến cấp thành một nhân tử. Lập luận đó là lập luận của @thm:rsac-factor-from-d, với cấp thay cho $ed - 1$.

::: proposition prop:rsac-order-factoring (Một ước từ một cấp)
Cho $N$ là số lẻ có ít nhất là hai ước nguyên tố phân biệt. Cho $a$ là một phần tử khả nghịch phân phối đều theo môđun $N$, và gọi $r$ là cấp của $a$ (@def:ord-order). Với xác suất ít nhất là $1/2$, cấp $r$ là số chẵn và $a^{r/2} \not\equiv -1 \pmod N$. Trong trường hợp đó, $\gcd(a^{r/2} - 1, N)$ là một ước thực sự của $N$.
:::

::: proof
Đặt $y = a^{r/2}$. Khi đó $y^2 = a^r \equiv 1$, và $y \not\equiv 1$ vì $r$ là cấp. Vậy $N$ chia hết $(y - 1)(y + 1)$. Nếu $\gcd(y - 1, N) = N$ thì $y \equiv 1$, và nếu ước chung lớn nhất này bằng 1 thì $N \mid y + 1$ và $y \equiv -1$. Cả hai trường hợp đều bị loại, nên ước chung lớn nhất là một ước thực sự.

Về xác suất, viết $N = \prod_{i=1}^k p_i^{e_i}$ với $k \ge 2$, và đặt $a_i = a \bmod p_i^{e_i}$. Theo @thm:zn-crt-map, các $a_i$ là những phần tử khả nghịch độc lập, phân phối đều. Gọi $r_i$ là cấp của $a_i$ và $v_i$ là số mũ của 2 trong $r_i$. Khi đó $r = \operatorname{lcm}(r_1, \ldots, r_k)$, nên số mũ của 2 trong $r$ là $v = \max_i v_i$. Theo @prop:ord-lift-prime-power, nhóm các phần tử khả nghịch theo môđun $p_i^{e_i}$ là nhóm cyclic, nên $-1$ là phần tử cấp 2 duy nhất của nhóm này.

Ta chỉ ra rằng $a$ thất bại khi và chỉ khi mọi $v_i$ đều bằng nhau. Nếu mọi $v_i$ đều bằng 0 thì $r$ lẻ. Nếu mọi $v_i$ đều bằng $v \ge 1$ thì $r/r_i$ lẻ, và $a_i^{r/2} = (a_i^{r_i/2})^{r/r_i}$. Ở đây $a_i^{r_i/2}$ có cấp 2, nên phần tử này là $-1$, và một lũy thừa lẻ của $-1$ là $-1$. Vậy $a^{r/2} \equiv -1$ theo môđun mỗi $p_i^{e_i}$, và theo môđun $N$. Nếu các $v_i$ không bằng nhau hết thì $v \ge 1$ và $r$ chẵn. Có một chỉ số $j$ với $v_j < v$, nên $r_j$ chia hết $r/2$ và $a^{r/2} \equiv 1 \pmod{p_j^{e_j}}$. Khi đó $a^{r/2} \not\equiv -1 \pmod N$.

Cố định $a_2, \ldots, a_k$. Nhóm các phần tử khả nghịch theo môđun $p_1^{e_1}$ là nhóm cyclic cấp $2^s t$ với $t$ lẻ và $s \ge 1$, có một phần tử sinh $g$. Lũy thừa $g^i$ có cấp $2^s t/\gcd(i, 2^s t)$, nên số mũ của 2 trong cấp này bằng $s$ khi và chỉ khi $i$ lẻ. Vậy một nửa số phần tử khả nghịch có $v_1 = s$ và một nửa có $v_1 < s$, và $v_1$ nhận mỗi giá trị với xác suất không vượt quá $1/2$. Vậy $\Pr[v_1 = v_2] \le 1/2$, và $a$ thất bại với xác suất không vượt quá $1/2$.
:::

Với $k$ ước nguyên tố phân biệt, cận trở thành $1 - 2^{1-k}$ (@exr:rsac-order-bound).

::: algorithm alg:rsac-order-factoring (Phân tích ra thừa số bằng một cấp)
1. đầu vào: một số lẻ $N$ có ít nhất là hai ước nguyên tố phân biệt
2. lặp lại:
3. $\quad$ chọn $a \leftarrow \{2, \ldots, N - 2\}$; nếu $g := \gcd(a, N) > 1$: trả về $g$
4. $\quad$ đặt $r :=$ cấp của $a$ theo môđun $N$
5. $\quad$ nếu $r$ chẵn và $y := a^{r/2} \bmod N$ khác $N - 1$: trả về $\gcd(y - 1, N)$
:::

Bước 3 bỏ đi $a = \pm 1$, hai giá trị luôn thất bại, nên theo @prop:rsac-order-factoring, mỗi vòng lặp thành công với xác suất ít nhất là $1/2$. Bước 4 là phần khó. Nếu làm theo cách cổ điển bằng cách tính $a, a^2, a^3, \ldots$, bước này có thể tốn khoảng $N$ phép nhân. Shor chỉ ra rằng một máy tính lượng tử tìm được cấp của một phần tử khả nghịch theo môđun $N$ trong thời gian đa thức theo $\log N$ [@shor1997]. Cùng với @alg:rsac-order-factoring, một máy tính như vậy phân tích $N$ trong thời gian đa thức. Vì lý do này, vào tháng 8 năm 2024, NIST công bố tiêu chuẩn FIPS 203, một cơ chế đóng gói khóa có độ an toàn dựa trên các bài toán về dàn chứ không dựa trên việc phân tích ra thừa số [@fips203].

::: example ex:rsac-order-factoring (Cấp của 2 theo môđun mẫu)
Với $N = 1032247 = 1019 \cdot 1013$ và $a = 2$, cấp của 2 là $1018 = 2 \cdot 509$ theo môđun 1019 và $92 = 2^2 \cdot 23$ theo môđun 1013. Hai số mũ của 2 là 1 và 2 khác nhau, nên $a = 2$ là tốt. Cấp của $a$ theo môđun $N$ là $\operatorname{lcm}(1018, 92) = 46828 = 2^2 \cdot 23 \cdot 509$, và $y = 2^{23414} \bmod N = 687826$, tức là $(1, -1)$ trong tọa độ theo môđun $1019$ và $1013$. Vậy $\gcd(y - 1, N) = 1019$ và $\gcd(y + 1, N) = 1013$. Cấp được tìm bằng cách dò, và cách này chỉ nhanh với một môđun nhỏ dùng làm ví dụ (@exr:rsac-order-compute).
:::

::: pitfall pit:rsac-order-classical (Phép quy dẫn chuyển chỗ cái khó)
@prop:rsac-order-factoring không làm cho việc phân tích ra thừa số trở nên dễ trên một máy tính cổ điển. Mệnh đề này chuyển toàn bộ công việc vào bước 4, và việc dò ở bước 4 có thể tốn khoảng $N$ phép nhân, nhiều hơn rất nhiều so với những gì các phương pháp sàng cần. Chỉ một phương pháp nhanh cho bước 4, chẳng hạn thuật toán lượng tử, mới thay đổi được điều này.
:::

::: check chk:rsac-factoring
1. Trong @ex:rsac-sieve, vì sao số nguyên tố 13 bị loại khỏi cơ sở nhân tử?
2. Hệ thức nào trong ba hệ thức của @ex:rsac-sieve có vectơ $(0, 0, 0, 1, 1)$, và vì sao số mũ của 3 ở đó là số chẵn?
3. Với $N = 1032247$, một phần tử khả nghịch $a$ có cấp $1018$ theo môđun 1019 và cấp $253 = 11 \cdot 23$ theo môđun 1013 có phải là tốt không?
:::
