---
title: "Lời giải"
source: content/D12-algorithms/01-ram-amortized/solutions.md
source_hash: "32e9f32c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:amz-ram
1. Giờ mỗi lượt tốn 5 bước: tính địa chỉ, đọc, cộng, tăng $i$ và kiểm tra. Cộng với 2 bước lúc bắt đầu, phép tính tổng tốn $5n + 2$ bước, hoặc $5n + 3$ nếu vòng lặp kiểm tra $i \le n$ thêm một lần lúc kết thúc. Cả hai đều là $\Theta(n)$.
2. Phần tử $a[i]$ đứng sau $i - 1$ phần tử, mỗi phần tử 2 từ, nên nó bắt đầu tại địa chỉ $b + 2(i - 1)$.
3. Một từ chứa được các số nhỏ hơn $2^w = n$. Sau $k$ lần bình phương thì $x = 2^{2^k}$, và số này chỉ vừa một từ khi $2^k < w$, nên chỉ trong ít hơn $\log_2 w = \log_2 \log_2 n$ bước. Một tích lớn hơn phải được tính theo từng phần.
:::

::: answer chk:amz-invariants
1. Vòng lặp kết thúc với R R R R W W W W W B B B sau 12 lượt và 7 phép đổi chỗ. Có 4 phép đổi chỗ cho các lá cờ đỏ, trong đó một phép đổi chỗ một lá cờ với chính nó, và 3 phép cho các lá cờ xanh.
2. $V = j - i + 1$. Trước một lượt thì $i < j$, nên $V \geq 2$, và sau lượt đó thì $V \geq 0$. Mỗi lượt làm $V$ nhỏ đi 2 hoặc 1. Vậy vòng lặp thực hiện nhiều nhất $n + 1$ lượt.
3. Giả thiết quy nạp chỉ đúng cho các số mũ nhỏ hơn, nên lời gọi phải dùng một số mũ nhỏ hơn. Với $n = 0$, $\lfloor 0/2 \rfloor = 0$ không nhỏ hơn, và thuật toán trả về 1 ở đó mà không gọi đệ quy.
:::

::: answer chk:amz-analysis
1. Với xác suất $1/2$, phép tìm kiếm thực hiện trung bình $(n+1)/2$ phép so sánh, và ngược lại nó thực hiện $n$ phép so sánh. Giá trị trung bình là $(n+1)/4 + n/2 = (3n + 1)/4$.
2. $\sqrt{x}$ tăng trên $[0, n]$, và $\int_0^n \sqrt{x}\,dx = \frac{2}{3} n^{3/2}$. Vậy $\frac{2}{3} n^{3/2} \le \sum_{k=1}^{n} \sqrt{k} \le \frac{2}{3} n^{3/2} + \sqrt{n}$, trong đó cận trên cộng số hạng cuối $\sqrt{n}$ vào tổng từ 0 đến $n - 1$.
3. Có, vì $2^n / 3^n = (2/3)^n \to 0$. Không: $\log_2 n! / (n \log_2 n) \to 1$ theo @prop:amz-log-factorial.
:::

::: answer chk:amz-aggregate
1. Các phép tăng từ 0 đến 100 là 100 phép tăng, và $s(100) = 3$. Vậy chúng lật $2 \cdot 100 - 3 = 197$ bit.
2. Chi phí là $6 + 4 + 3 + 5 = 18$, vì multipop thứ hai thấy 5 phần tử. Có 12 thao tác, và cận là $2 \cdot 12 = 24$.
3. Sức chứa là 128, lũy thừa nhỏ nhất của 2 không nhỏ hơn 100. Các lần sao chép là $1 + 2 + 4 + \dots + 64 = 127$ phần tử.
:::

::: answer chk:amz-accounting
1. Một phép thêm cộng 1 vào $n$, nên $2n - c$ tăng 2 và bất biến cần thêm 2 tín dụng. Nói cách khác, $c/2$ phép thêm kể từ lần tăng gần nhất phải trả cho việc sao chép cả $c$ phần tử, kể cả các phần tử cũ.
2. Viết các ngăn xếp từ đáy lên đỉnh. Sau các phép enqueue, $\mathit{In} = 1, 2, 3$, với chi phí 3. Phép dequeue đầu tiên chuyển cả ba phần tử, nên $\mathit{Out} = 3, 2, 1$, và lấy ra 1, với chi phí 7. Phép thứ hai lấy ra 2, với chi phí 1. Sau đó $\mathit{In} = 4, 5$, với chi phí 2. Phép dequeue tiếp theo lấy ra 3, với chi phí 1. Phép tiếp theo chuyển 4 và 5 rồi lấy ra 4, với chi phí 5, và phép cuối lấy ra 5, với chi phí 1. Tổng là 20, bằng $3e + d = 15 + 5$.
3. Các phần tử mới hơn của $\mathit{In}$ nằm đè lên các phần tử cũ hơn của $\mathit{Out}$. Ví dụ, enqueue 1 và 2, dequeue, trả về 1, và enqueue 3. Khi đó một phép dequeue chuyển 3 lên trên 2 và trả về 3 thay vì 2.
:::

::: answer chk:amz-potential
1. Chứng minh của @thm:amz-potential-method dùng $\Phi(D_0) = 0$ để bỏ $\Phi(D_0)$ khỏi tổng. Một bộ đếm bắt đầu tại $2^k - 1$ có $\Phi(D_0) = k$, và phép tăng đầu tiên của nó tốn $k + 1$. Khi đó $m$ phép tăng tốn $2m + k - \Phi(D_m)$, và số này có thể vượt quá $2m$.
2. Các giá trị là $\max(2, -1) = 2$, $\max(0, 0) = 0$, $\max(-2, 1) = 1$ và $\max(-4, 2) = 2$.
3. Không. $\Phi = c - n$ bằng 0 lúc bắt đầu và không âm về sau. Nhưng một phép thêm vào một khối đầy có sức chứa $c$ tốn $1 + c$ và nâng $\Phi$ từ 0 lên $c - 1$, nên chi phí khấu hao của nó là $2c$. Một phép xóa giảm một nửa khối thì không sao: chi phí khấu hao của nó là $2 + n' - c/2 < 2$.
:::

::: answer chk:amz-expected
1. Các kỷ lục là 2, 7 và 8. Số kỷ lục là 3.
2. $H_4 = 1 + 1/2 + 1/3 + 1/4 = 25/12$. Chỉ có 1 2 3 4 có 4 kỷ lục. Các thứ tự có 1 kỷ lục là 6 thứ tự bắt đầu bằng 4.
3. Công ty xáo trộn danh sách vẫn có chi phí kỳ vọng $n c_i + c_h H_n$. Công ty phỏng vấn theo thứ tự của công ty môi giới tuyển cả $n$ ứng viên, nên cận trường hợp trung bình của nó không áp dụng được.
:::

## Bài tập

::: solution exr:amz-count-steps
1. Dòng trong chạy $1 + 2 + \dots + n = n(n+1)/2$ lần.
2. Mỗi lượt giảm $i$ một nửa, nên vòng lặp chạy chừng nào $i \geq 2$, và $i$ bằng $\lfloor n/2^t \rfloor$ sau $t$ lượt. Nó thực hiện $\lfloor \log_2 n \rfloor$ lượt.
3. Với mỗi $i$, vòng lặp trong chạy $\lfloor n/i \rfloor$ lần. Tổng $\sum_{i=1}^{n} \lfloor n/i \rfloor$ nằm giữa $n H_n - n$ và $n H_n$, nên nó là $\Theta(n \log n)$ theo @prop:harmonic-log. Với $n = 10$, tổng bằng 27.
:::

::: solution exr:amz-find-invariant
1. Trước lượt với $i$, $m = \max(a[1], \dots, a[i-1])$. Lúc kết thúc, $m$ là phần tử lớn nhất của $a[1..n]$.
2. $p = 2^i$. Khi vòng lặp dừng, $i = n$, nên $p = 2^n$.
3. $a = qb + r$ và $r \geq 0$. Khi vòng lặp dừng, còn có $r < b$, nên $q = \lfloor a/b \rfloor$ và $r = a \bmod b$. Biến thiên là $r$.
:::

::: solution exr:amz-increments-by-hand
1. Số lần lật là 1, 2, 1, 3, 1, 2, 1, 4, và cứ thế, với 6 ở phép tăng cuối từ 31 lên 32. Bit $j$ lật $32/2^j$ lần, nên tổng là $32 + 16 + 8 + 4 + 2 + 1 = 63 = 2 \cdot 32 - s(32)$.
2. Từ 11 đến 16, số lần lật là 3, 1, 2, 1 và 5, tất cả là 12. Ở đây $\Phi(D_0) = s(11) = 3$ và $\Phi(D_5) = s(16) = 1$, nên $2m + \Phi(D_0) - \Phi(D_m) = 10 + 3 - 1 = 12$. Hai số khớp nhau, như @thm:amz-potential-method nói với chi phí khấu hao 2.
:::

::: solution exr:amz-two-counters
Vòng lặp giữ $0 \le i \le j$, nên $V \geq j - i \geq 0$, và $V$ nhận giá trị trong $\mathbb{N}$, vì $j(j+3)$ chẵn. Một lượt với $i < j$ cộng 1 vào $i$ và làm $V$ nhỏ đi 1. Một lượt với $i = j$ đổi $V$ từ $j(j+3)/2 - j = j(j+1)/2$ thành $(j-1)(j+2)/2 = j(j+1)/2 - 1$. Vậy $V$ giảm đúng 1 ở mỗi lượt, và vòng lặp dừng tại $V = 0$. Nó thực hiện $n(n+3)/2$ lượt.
:::

::: solution exr:amz-counter-reset
1. Thực hiện một phép tăng và một Reset, lặp đi lặp lại. Mỗi cặp tốn $1 + k$, nên $m$ thao tác tốn khoảng $m(k+1)/2$.
2. Một phép tăng lật các bit $0, \dots, t$ đặt $h$ thành $\max(h, t + 1)$. Vì các bit từ $h$ trở đi bằng 0 nên $t \le h$, và $h$ tăng nhiều nhất 1. Phép tăng tốn $t + 1$, thay đổi số chữ số một một lượng $1 - t$ và thay đổi $h$ nhiều nhất 1, nên chi phí khấu hao của nó nhiều nhất là 3. Reset tốn $1 + h$ và làm $\Phi$ giảm từ $(\text{số chữ số một}) + h$ xuống 0, nên chi phí khấu hao của nó nhiều nhất là 1. Giờ $\Phi \geq 0$ và $\Phi(D_0) = 0$, và @thm:amz-potential-method cho cận $3m$.
:::

::: solution exr:amz-growth-three-halves
Lấy một $g > 1$ tổng quát và $\Phi = (gn - c)/(g - 1)$, nên $\Phi = 3n - 2c$ khi $g = 3/2$. Lúc bắt đầu $\Phi = 0$. Một lần tăng từ $c$ lên $\lceil gc \rceil < gc + 1 \le g(c + 1)$ để lại $n = c + 1$ phần tử, nên $\Phi \geq 0$ sau đó, và các phép thêm không tăng khối làm $\Phi$ lớn hơn. Một phép thêm không tăng khối tốn 1 và nâng $\Phi$ thêm $g/(g-1)$, nên chi phí khấu hao của nó là $(2g - 1)/(g - 1)$. Một phép thêm vào một khối đầy với $n = c \geq 1$ tốn $1 + c$. Trước phép thêm $\Phi = c$, và sau nó $\Phi = (g(c+1) - \lceil gc \rceil)/(g - 1) \le g/(g - 1)$. Vậy chi phí khấu hao của nó nhiều nhất là $1 + g/(g-1) = (2g-1)/(g-1)$. Phép thêm đầu tiên tốn 1 và nâng $\Phi$ lên 1, nên chi phí khấu hao của nó là 2. Với $g = 3/2$, cận là 4, nên $n$ phép thêm tốn nhiều nhất $4n$ bước.
:::

::: solution exr:amz-multipush
1. Xen kẽ multipush($k$) và multipop($k$). Mỗi thao tác tốn $k$, nên $m$ thao tác tốn $mk$, lớn hơn $Cm$ khi $k > C$.
2. Mỗi phần tử bị lấy ra nhiều nhất một lần. Vậy chi phí là số phần tử được đẩy vào cộng số phần tử bị lấy ra, nhiều nhất là hai lần số phần tử được đẩy vào. Với $\Phi$ là kích thước của ngăn xếp, phép đẩy vào có chi phí khấu hao 2, multipush($k$) có $2k$, còn phép lấy ra và multipop có 0.
:::

::: solution exr:amz-factorial-bounds
Hàm $\ln x$ tăng và có nguyên hàm $x \ln x - x$, nên $\int_1^n \ln x\,dx = n \ln n - n + 1$. @prop:amz-sum-integral trên $[1, n]$ cho $\sum_{k=2}^{n} \ln k \geq n \ln n - n + 1$, tức là $n! \geq e (n/e)^n$. Nó cũng cho $\sum_{k=1}^{n-1} \ln k \le n \ln n - n + 1$, và cộng thêm $\ln n$ cho $n! \le e n (n/e)^n$. Với $n = 10$, các cận là $1{,}234{,}098 \le 3{,}628{,}800 \le 12{,}340{,}980$.
:::

::: solution exr:amz-hiring-changes
1. Các lần thay là các kỷ lục sau kỷ lục đầu tiên, nên số kỳ vọng của chúng là $H_n - 1$ theo @thm:amz-records.
2. Có đúng một lần tuyển khi ứng viên giỏi nhất đến đầu tiên, với xác suất $1/n$. Có $n$ lần tuyển chỉ với thứ tự từ người kém nhất đến người giỏi nhất, với xác suất $1/n!$.
3. Viết các ứng viên theo thứ hạng, 3 là người giỏi nhất. Thứ tự 1 2 3 có 3 lần tuyển; 1 3 2, 2 1 3 và 2 3 1 có 2; 3 1 2 và 3 2 1 có 1. Giá trị trung bình là $(3 + 6 + 2)/6 = 11/6 = H_3$.
:::

::: solution exr:amz-shrink-potential
1. Với $\Phi = \max(2n - c, 0)$, một phép xóa giảm một nửa khối có $\Phi = 0$ cả trước và sau nó. Chi phí khấu hao của nó là chi phí thực $1 + n'$, khoảng $c/4$. Ví dụ, sau $2^k + 1$ phép thêm thì sức chứa là $2^{k+1}$. Phép xóa thứ $(2^{k-1} + 2)$ để lại $2^{k-1} - 1$ phần tử, giảm một nửa khối và sao chép tất cả chúng.
2. Lấy $n = 2^k + 1$ phép thêm. Các lần ghi tốn $n$ và các lần sao chép tốn $1 + 2 + \dots + 2^k = 2^{k+1} - 1$. Tổng là $3 \cdot 2^k = 3n - 3$, nên giá trị trung bình tiến tới 3.
3. Hai số hạng không thể cùng âm, nên $\Phi \geq 0$, và $\Phi(0, 0) = 0$. Một phép thêm không tăng khối có chi phí khấu hao nhiều nhất $1 + 2 = 3$. Một phép thêm vào một khối đầy có sức chứa $c \geq 1$ tốn $1 + c$ và đổi $\Phi$ từ $c$ thành 2, nên chi phí khấu hao của nó là 3. Một phép xóa không giảm khối nâng số hạng thứ hai thêm 3, nên chi phí khấu hao của nó nhiều nhất là 4. Một phép xóa giảm một nửa khối, với $n'$ phần tử sau nó và $3n' < c$, tốn $1 + n'$. Giá trị trước đó ít nhất là $3(c/2 - n' - 1)$, và giá trị sau đó là $\max(2n' - c/2, 3c/4 - 3n')$. Nếu số hạng thứ nhất lớn hơn thì chi phí khấu hao nhiều nhất là $4 + 6n' - 2c < 4$. Nếu số hạng thứ hai lớn hơn thì nó nhiều nhất là $4 + n' - 3c/4 < 4$. Với $c = 1$ nó bằng 0.
:::

::: solution exr:amz-decrement
Chọn $k$ với $2(k+1)/3 > C$. Thực hiện $2^k - 1$ phép tăng, tốn ít hơn $2^{k+1}$ và để bộ đếm ở $2^k - 1$. Sau đó thực hiện một phép tăng và một phép giảm, $2^k$ lần. Mỗi phép đổi $2^k - 1$ thành $2^k$ hoặc ngược lại và lật $k + 1$ bit. Tổng cộng có $m = 2^k - 1 + 2^{k+1} < 3 \cdot 2^k$ thao tác, và chúng tốn ít nhất $2^{k+1}(k + 1) > \frac{2(k+1)}{3} m > Cm$.
:::

::: solution exr:amz-deque
Mỗi ngăn xếp giữ phần của nó với đầu tương ứng của hàng đợi hai đầu ở trên đỉnh. Một phép đẩy vào hay lấy ra ở một đầu dùng ngăn xếp của chính đầu đó. Một phép lấy ra thấy ngăn xếp của nó rỗng sẽ lấy ra phần tử duy nhất của ngăn xếp kia nếu ngăn xếp đó giữ một phần tử, và trả về “rỗng” nếu cả hai đều rỗng. Nếu ngăn xếp kia, chẳng hạn $R$, giữ $n \geq 2$ phần tử, đặt $h = \lfloor n/2 \rfloor$. Lấy $n - h$ phần tử trên cùng của $R$ ra và đẩy vào ngăn xếp thứ ba. Sau đó lấy $h$ phần tử còn lại của $R$ ra và đẩy chúng vào $L$, để đầu trái của hàng đợi hai đầu nằm trên đỉnh của $L$. Rồi chuyển ngăn xếp thứ ba trở lại $R$. Phép chia này tốn $2n + 2(n - h) \le 3n + 1$ lần đẩy vào và lấy ra.

Một phép đẩy vào hay lấy ra không có phép chia tốn 1 và thay đổi $\Phi$ nhiều nhất 4, nên chi phí khấu hao của nó nhiều nhất là 5. Một phép lấy ra có phép chia bắt đầu với $\Phi = 4n$. Sau phép chia và phép lấy ra, các kích thước chênh nhau nhiều nhất 2, nên $\Phi \le 8$, và chi phí khấu hao nhiều nhất là $3n + 2 + 8 - 4n \le 8$. Giờ $\Phi(D_0) = 0$ và $\Phi \geq 0$, nên $m$ thao tác tốn nhiều nhất $8m$.
:::

::: solution exr:amz-random-search
Phép tìm kiếm xem một vị trí chứa $x$, và mỗi vị trí không chứa $x$ đứng trước cả $k$ vị trí chứa $x$ trong thứ tự ngẫu nhiên. Xét một vị trí không chứa $x$ và $k$ vị trí chứa $x$. Mỗi vị trí trong $k + 1$ vị trí này có cùng khả năng đứng đầu trong số chúng, nên vị trí đang xét đứng đầu với xác suất $1/(k+1)$. Theo tính tuyến tính của kỳ vọng, giá trị trung bình là $1 + (n - k)/(k+1) = (n+1)/(k+1)$ với mọi danh sách. Tìm kiếm tuyến tính từ bên trái xem $n - k + 1$ vị trí trong trường hợp xấu nhất, khi $x$ chiếm $k$ vị trí cuối. Với $k = 1$, phép tìm kiếm ngẫu nhiên hóa có giá trị trung bình $(n+1)/2$ trên mọi danh sách, còn tìm kiếm tuyến tính có trường hợp xấu nhất $n$.
:::

::: solution exr:amz-records-cycles
Cho một hoán vị $\pi$, viết mỗi chu trình với phần tử lớn nhất của nó đứng đầu, xếp các chu trình theo thứ tự tăng của các phần tử này, và bỏ các dấu ngoặc. Ta được một dãy $w$ của $1, \dots, n$. Phần tử đầu tiên của một chu trình là một kỷ lục của $w$: nó lớn hơn các phần tử còn lại của chu trình của nó và lớn hơn mọi phần tử của các chu trình trước, vì các phần tử lớn nhất của chúng nhỏ hơn. Mọi phần tử khác không phải là kỷ lục, vì phần tử đầu tiên của chu trình chứa nó đứng trước nó và lớn hơn nó. Để lấy lại $\pi$ từ $w$, mở một chu trình mới tại mỗi kỷ lục. Vậy ánh xạ là một song ánh biến $k$ chu trình thành $k$ kỷ lục. Nó biến luật đều thành luật đều, và do đó hai số có cùng luật. Theo @thm:amz-records, số chu trình trung bình là $H_n$.
:::

::: solution exr:amz-splay-path
1. Cho các mức tính $\hat{c}_i$ và các tín dụng không bao giờ âm, gọi $\Phi_i$ là số tín dụng được lưu sau $i$ thao tác. Khi đó $\Phi_0 = 0$, $\Phi_i \geq 0$ và $\hat{c}_i = c_i + \Phi_i - \Phi_{i-1}$. $\Phi_i$ này có thể phụ thuộc vào lịch sử chứ không chỉ vào trạng thái, nhưng chứng minh bằng tổng triệt tiêu của @thm:amz-potential-method chỉ dùng các số $\Phi_i$. Ngược lại, cho một thế năng, tính $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$ và giữ $\Phi(D_i)$ tín dụng trong một kho chung. Kho này không bao giờ âm. Vậy hai cách nhìn chứng minh được cùng các cận.
2. Một phép quay đưa số lên một bậc, nên một phép tìm kiếm tốn số phép quay bằng độ sâu của số đó. Phép tìm kiếm đầu tiên đưa 1 lên từ độ sâu $n - 1$. Sau đó 1 là gốc, và con phải của nó là đường đi $n, n-1, \dots, 2$, mỗi số có con trái của nó. Theo quy nạp, trước phép tìm kiếm $k \geq 2$, gốc là $k - 1$, với đường đi bên trái $k - 2, \dots, 1$ và con phải $n$, đỉnh của đường đi bên trái $n, n-1, \dots, k$. Số $k$ có độ sâu $n - k + 1$. Đưa nó lên theo đường đi làm nó thành gốc của cây con đó, với đường đi bên phải $n, \dots, k + 1$, và thêm một phép quay nâng nó lên trên $k - 1$. Vậy khẳng định đúng với $k + 1$. Tổng là $(n - 1) + \sum_{k=2}^{n} (n - k + 1) = (n - 1) + n(n - 1)/2 = (n - 1)(n + 2)/2$ phép quay. Sau phép tìm kiếm $n$, gốc là $n$ với đường đi bên trái $n - 1, \dots, 1$, là cây lúc bắt đầu.
3. Lặp lại vòng này. Mỗi vòng gồm $n$ phép tìm kiếm tốn $(n-1)(n+2)/2$ phép quay, khoảng $n/2$ cho mỗi phép tìm kiếm. Vậy $m$ phép tìm kiếm tốn $\Theta(mn)$, và không có chi phí khấu hao $O(\log n)$.
:::

::: solution exr:amz-knuth-omega
1. Với $n$ chẵn, $f(n) = n^2 \geq n$, nên $f(n) \geq n$ với vô hạn $n$, và $f(n) = \Omega(n)$ theo nghĩa của Hardy và Littlewood. Với $n$ lẻ, $f(n) = 1$, và $1 \geq Cn$ sai với mọi $C > 0$ và mọi số lẻ $n > 1/C$. Vậy $f$ không là $\Omega(n)$ theo nghĩa của Knuth. Nó không là $O(n)$, vì $n^2 \le Cn$ sai với mọi số chẵn $n > C$.
2. $f(n) = o(g(n))$ có nghĩa là với mọi $C > 0$, $f(n) < C g(n)$ với mọi $n$ đủ lớn. Phủ định của nó là: với một $C > 0$ nào đó, $f(n) \geq C g(n)$ với vô hạn $n$. Đó là $\Omega$ theo nghĩa Hardy và Littlewood.
3. Theo nghĩa của Hardy và Littlewood, $T(n) \geq C n \log n$ chỉ với vô hạn $n$, ví dụ chỉ với các lũy thừa của 2, và cận này không nói gì về các kích thước khác. Theo nghĩa của Knuth, nó đúng với mọi $n \geq n_0$. Chỉ nghĩa này cho một cận dưới với mọi kích thước đủ lớn, và do đó nó là nghĩa khớp với các cận trên của $O$.
:::

::: solution exr:amz-growth-compute
Một chương trình trong ngôn ngữ bất kỳ giữ $n$, $c$ và tổng chi phí. Ở mỗi phép thêm, nó cộng $n$ vào chi phí và đặt $c = \max(1, \lceil gc \rceil)$ nếu $n = c$, rồi nó cộng 1 và tăng $n$. Với $n = 10^6$, các giá trị trung bình là 5.489, 3.100, 2.049 và 1.797 cho $g = 1.25$, $1.5$, $2$ và $3$, so với các cận 6, 4, 3 và 2.5. Giá trị trung bình gần cận nhất ngay sau một lần tăng, khi mọi phần tử đã được sao chép một lần và mới có ít phần tử mới. Với $g = 2$ và $n = 2^{19} + 1 = 524{,}289$, giá trị trung bình là $(524{,}289 + 2^{20} - 1)/524{,}289 \approx 2.99999$. $g$ lớn hơn cho ít lần sao chép hơn nhưng phí nhiều bộ nhớ hơn, tới một phần $1 - 1/g$ của khối.
:::
