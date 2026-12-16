---
title: Khi cận và ví dụ gặp nhau
source: content/D11-olympiad-combinatorics/11-construction-proofs/05-cons-sharp.md
source_hash: "af2d675b"
translator: agent
reviewed_by: ""
---

Phần lớn các bài toán hỏi giá trị lớn nhất hay nhỏ nhất có dạng của @sec:cons-bound-and-example: một lập luận rằng không đối tượng nào làm tốt hơn một giá trị nào đó, và một ví dụ đạt được giá trị đó. Trong các bài toán của mục này, cả hai nửa đều khó, và ví dụ cho ta biết nên tìm lập luận nào. Phép xây dựng cho thấy chỗ nào không còn dư địa, và chứng minh cận phải chính xác tại những chỗ đó.

## Đường đi ninja

::: proposition prop:cons-japanese (IMO 2023, Bài 5)
Cho $n$ là một số nguyên dương. Một tam giác Nhật Bản gồm $1 + 2 + \dots + n$ hình tròn được xếp thành hình tam giác đều sao cho với mỗi $i = 1, 2, \dots, n$, hàng thứ $i$ chứa đúng $i$ hình tròn, trong đó đúng một hình tròn được tô màu đỏ. Một đường đi ninja trong một tam giác Nhật Bản là một dãy gồm $n$ hình tròn thu được bằng cách bắt đầu ở hàng trên cùng, rồi lặp lại việc đi từ một hình tròn đến một trong hai hình tròn ngay bên dưới nó và kết thúc ở hàng dưới cùng.

Theo $n$, tìm $k$ lớn nhất sao cho trong mỗi tam giác Nhật Bản có một đường đi ninja chứa ít nhất $k$ hình tròn đỏ.

Đây là Bài 5 của kỳ thi Olympic tổ chức tại Chiba [@imo2023]; đề thi chính thức cũng có một ví dụ với $n = 6$. Câu trả lời là $k = \lfloor \log_2 n \rfloor + 1$.
:::

Đánh số các hình tròn của hàng $i$ từ 1 đến $i$, từ trái sang. Từ hình tròn $j$ của hàng $i$, một đường đi đến hình tròn $j$ hoặc hình tròn $j + 1$ của hàng $i + 1$. Vậy dọc theo một đường đi, vị trí của hình tròn tăng 0 hoặc 1 từ mỗi hàng sang hàng tiếp theo.

*Ví dụ.* Mỗi số hàng $i$ có đúng một dạng $i = 2^t + s$ với $0 \le s < 2^t$. Đặt hình tròn đỏ của hàng $2^t + s$ ở vị trí $2s + 1$. Vị trí này tồn tại, vì $2s + 1 \le s + 2^t$. Các hàng từ $2^t$ đến $2^{t+1} - 1$ tạo thành một nhóm, và các hình tròn đỏ của một nhóm nằm trên một đường thẳng dịch hai vị trí sau mỗi hàng, như ở bên trái của @fig:cons-japanese.

::: figure fig:cons-japanese {fig=d11-cons-japanese}
Trái: ví dụ với $n = 7$. Hàng $2^t + s$ có hình tròn đỏ (một chấm đặc) ở vị trí $2s + 1$. Các đường nét đứt chia các hàng thành các nhóm 1, rồi 2 đến 3, rồi 4 đến 7. Một đường đi tốt nhất (nét đậm) gặp một hình tròn đỏ trong mỗi nhóm, tổng cộng 3. Phải: cùng tam giác đó, với số $f$ trong mỗi hình tròn: số hình tròn đỏ lớn nhất trên một đường đi từ đỉnh đến hình tròn đó.
:::

::: lemma lem:cons-japanese-group (Mỗi nhóm một hình tròn đỏ)
Trong ví dụ, một đường đi ninja chứa nhiều nhất một hình tròn đỏ từ mỗi nhóm.
:::

::: proof
Giả sử một đường đi chứa hình tròn đỏ của hàng $2^t + s_1$, ở vị trí $2 s_1 + 1$. Cho $s_1 < s_2 < 2^t$. Từ hàng $2^t + s_1$ đến hàng $2^t + s_2$, vị trí tăng nhiều nhất $s_2 - s_1$. Vậy ở hàng $2^t + s_2$, đường đi ở vị trí nhiều nhất $2 s_1 + 1 + s_2 - s_1 = s_1 + s_2 + 1$. Số này nhỏ hơn $2 s_2 + 1$, vị trí của hình tròn đỏ trong hàng đó.
:::

Các hàng từ 1 đến $n$ gặp các nhóm với $t = 0, 1, \dots, \lfloor \log_2 n \rfloor$. Vậy trong ví dụ không đường đi nào có quá $\lfloor \log_2 n \rfloor + 1$ hình tròn đỏ, và $k \le \lfloor \log_2 n \rfloor + 1$.

*Cận.* Bây giờ lấy một tam giác Nhật Bản bất kỳ. Với hình tròn $j$ của hàng $i$, cho $f(i, j)$ là số hình tròn đỏ lớn nhất trên một đường đi từ đỉnh đến hình tròn đó. Khi đó $f(1, 1) = 1$, và

$$
f(i + 1, j) = \max\bigl(f(i, j - 1), f(i, j)\bigr) + \varepsilon(i + 1, j),
$$ {#eq:cons-ninja}

trong đó số hạng có vị trí nằm ngoài hàng bị bỏ đi, và $\varepsilon(i + 1, j)$ bằng 1 khi hình tròn có màu đỏ và bằng 0 khi không. Phía bên phải của @fig:cons-japanese cho thấy các số này. Cho $S_i$ là tổng và $M_i$ là số lớn nhất trong các số $f(i, 1), \dots, f(i, i)$. Ta muốn $M_n \ge \lfloor \log_2 n \rfloor + 1$. Một hàng đơn lẻ không cho cận dưới tốt cho $M_i$, nên ta theo dõi các tổng, một chứng minh mà ghi chú của E. Chen ghi công cho H. Ng [@chen2023].

::: lemma lem:cons-ninja-sum (Các tổng tăng lên)
Với mỗi $i \ge 1$, $S_{i+1} \ge S_i + M_i + 1$, và $M_i \ge S_i / i$.
:::

::: proof
Khẳng định thứ hai đúng vì số lớn nhất trong $i$ số ít nhất bằng trung bình của chúng. Với khẳng định thứ nhất, cho $f(i, m) = M_i$. Theo @eq:cons-ninja, $f(i + 1, j) \ge f(i, j)$ với $j \le m$, và $f(i + 1, j) \ge f(i, j - 1)$ với $j \ge m + 1$. Cộng $i + 1$ bất đẳng thức này. Các giá trị $f(i, 1), \dots, f(i, m)$ xuất hiện ở vế phải một lần, và $f(i, m), \dots, f(i, i)$ xuất hiện một lần. Vậy vế phải là $S_i + f(i, m) = S_i + M_i$. Hình tròn đỏ của hàng $i + 1$ cộng thêm 1.
:::

::: proof (Chứng minh @prop:cons-japanese)
Ví dụ cho $k \le \lfloor \log_2 n \rfloor + 1$. Với chiều ngược lại, viết $n = 2^c + r$ với $0 \le r < 2^c$, nên $c = \lfloor \log_2 n \rfloor$. Ta chứng minh bằng quy nạp theo $n$ rằng

$$
S_n \ge c n + 2 r + 1.
$$

Với $n = 1$ ta có $c = r = 0$ và $S_1 = 1$. Giả sử khẳng định đúng với $n$. Theo @lem:cons-ninja-sum, $M_n \ge S_n / n \ge c + (2r + 1)/n$. Ở đây $2r + 1 > 0$, và $M_n$ là số nguyên, nên $M_n \ge c + 1$. Khi đó

$$
S_{n+1} \ge S_n + M_n + 1 \ge c n + 2r + 1 + c + 2 = c(n + 1) + 2(r + 1) + 1.
$$

Nếu $r + 1 < 2^c$, thì $n + 1 = 2^c + (r + 1)$ và đây là khẳng định với $n + 1$. Nếu $r + 1 = 2^c$, thì $n + 1 = 2^{c+1}$, và khẳng định với $n + 1$ có dạng $S_{n+1} \ge (c + 1)(n + 1) + 1$. Đây là cùng một số, vì $2(r + 1) = 2^{c+1} = n + 1$.

Bước trên cũng cho thấy $M_n \ge c + 1$ với mọi $n$. Số lớn nhất trong hàng cuối là số hình tròn đỏ nhiều nhất trên một đường đi ninja, nên có một đường đi có ít nhất $\lfloor \log_2 n \rfloor + 1$ hình tròn đỏ.
:::

Ví dụ và cận khớp nhau, không còn chút dư địa nào. Với ví dụ, một phép tính ngắn cho $S_n = c n + 2r + 1$, với đẳng thức xảy ra với mỗi $n$ đến 40. Vậy mỗi bất đẳng thức trong chứng minh đều là đẳng thức với ví dụ. Trường hợp $n = 4$ trong @exr:cons-japanese-four là một kiểm tra nhỏ cho cả hai nửa.

## Những viên đá ở khoảng cách căn 5

::: proposition prop:cons-stones (IMO 2018, Bài 4)
Một vị trí là một điểm $(x, y)$ bất kỳ trong mặt phẳng sao cho $x$ và $y$ đều là các số nguyên dương nhỏ hơn hoặc bằng 20.

Ban đầu, mỗi vị trí trong 400 vị trí đều trống. Amy và Ben lần lượt đặt các viên đá, Amy đi trước. Đến lượt mình, Amy đặt một viên đá đỏ mới vào một vị trí trống sao cho khoảng cách giữa hai vị trí bất kỳ có đá đỏ không bằng $\sqrt{5}$. Đến lượt mình, Ben đặt một viên đá xanh mới vào một vị trí trống bất kỳ. (Một vị trí có đá xanh được phép cách mọi vị trí có đá khác một khoảng bất kỳ.) Họ dừng lại ngay khi một người chơi không thể đặt đá.

Tìm $K$ lớn nhất sao cho Amy có thể bảo đảm rằng cô đặt được ít nhất $K$ viên đá đỏ, bất kể Ben đặt các viên đá xanh như thế nào.

Đây là Bài 4 của kỳ thi Olympic tổ chức tại Cluj-Napoca [@imo2018]. Câu trả lời là $K = 100$.
:::

Hai vị trí cách nhau $\sqrt{5}$ đúng khi chúng khác nhau 1 ở một tọa độ và 2 ở tọa độ kia, như nước đi của quân mã trên bàn cờ. Ở đây mỗi người chơi có một chiến lược, và mỗi chiến lược là một phép xây dựng: chiến lược của Amy cho cận $K \ge 100$, và chiến lược của Ben cho $K \le 100$. @fig:cons-stones cho thấy hai chiến lược.

::: figure fig:cons-stones {fig=d11-cons-stones}
Trái: các vị trí của một góc 6 nhân 6, với chấm đặc ở chỗ $x + y$ chẵn. Tám bước có độ dài $\sqrt{5}$ từ một chấm đặc đều kết thúc ở chấm rỗng. Phải: một khối 4 nhân 4 vị trí được chia thành bốn chu trình gồm bốn vị trí, vẽ bằng bốn loại đường. Mỗi bước của một chu trình có độ dài $\sqrt{5}$.
:::

::: proof (Chứng minh @prop:cons-stones)
*Amy có thể đặt 100 viên đá.* Một bước có độ dài $\sqrt{5}$ làm $x + y$ thay đổi 1 hoặc 3, một số lẻ. Vậy hai vị trí với $x + y$ chẵn không bao giờ cách nhau $\sqrt{5}$, như ở bên trái của @fig:cons-stones. Có 200 vị trí như vậy. Amy đặt mỗi viên đá vào một vị trí trống với $x + y$ chẵn, và quy tắc khoảng cách luôn được thỏa mãn. Trước lượt thứ $i$ của cô, hai người chơi đã đặt $2(i - 1)$ viên đá. Với $i \le 100$ số này nhiều nhất là 198, nên vẫn còn một vị trí trống với $x + y$ chẵn.

*Ben có thể chặn Amy ở 100.* Chia bàn thành 25 khối 4 nhân 4 vị trí. Chia mỗi khối thành bốn chu trình, như ở bên phải của @fig:cons-stones. Với các vị trí của một khối được đánh số từ $(0, 0)$ đến $(3, 3)$, các chu trình là

- $(0, 0), (1, 2), (3, 3), (2, 1)$;
- $(0, 1), (2, 0), (3, 2), (1, 3)$;
- $(0, 2), (1, 0), (3, 1), (2, 3)$;
- $(0, 3), (2, 2), (3, 0), (1, 1)$.

Trong mỗi chu trình, các vị trí liên tiếp, và cả vị trí cuối với vị trí đầu, cách nhau $\sqrt{5}$. Điều này cho 100 chu trình phủ kín bàn. Khi Amy đặt một viên đá, Ben đặt viên đá của mình vào vị trí đối diện trong cùng chu trình, cách hai bước.

Ta chứng tỏ rằng điều này luôn làm được và mỗi chu trình nhận nhiều nhất một viên đá đỏ. Ben chỉ đặt đá trong chu trình của viên đá đỏ ở lượt ngay trước. Vậy một chu trình không có đá đỏ thì trống. Khi Amy đặt viên đá đỏ đầu tiên vào một chu trình, vị trí đối diện còn trống, và Ben lấy nó. Sau đó, hai vị trí còn lại trong chu trình cách viên đá đỏ $\sqrt{5}$, nên Amy không bao giờ dùng được chúng. Vậy Amy đặt nhiều nhất một viên đá trong mỗi chu trình trong 100 chu trình.
:::

Hai nửa của chứng minh gặp cùng một số theo những cách khác nhau. Amy dùng một nửa bàn, và Ben khiến mỗi viên đá đỏ tốn bốn vị trí. Trong @exr:cons-stones-small, cùng hai chiến lược đó hoạt động trên một bàn nhỏ hơn.

::: check chk:cons-sharp
1. Trong ví dụ của @prop:cons-japanese với $n = 12$, hình tròn đỏ của hàng 12 ở đâu?
2. Vì sao ví dụ cho thấy $k \le \lfloor \log_2 n \rfloor + 1$, mà không phải bất đẳng thức kia?
3. Tính $S_1, S_2, S_3$ cho tam giác ở bên trái của @fig:cons-japanese, và so sánh chúng với cận $c n + 2r + 1$.
4. Trong chiến lược của Ben, vì sao một chu trình không bao giờ chứa hai viên đá đỏ?
:::
