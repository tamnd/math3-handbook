---
title: "Đếm mà không cần dấu"
source: content/D14-computational-complexity/03-space-complexity/05-spcx-counting.md
source_hash: "14d4357a"
translator: agent
reviewed_by: ""
---

Một máy không tất định có thể xác nhận rằng một đường đi tồn tại, vì máy có thể đoán đường đi đó. Làm thế nào để máy xác nhận rằng không có đường đi nào? Máy có thể tìm cách xem hết mọi đỉnh mà $s$ đi tới được. Nhưng máy không có bộ nhớ cho các dấu. Vậy làm sao máy biết rằng mình đã xem tất cả các đỉnh đó?

N. Immerman và R. Szelepcsényi đã tìm ra câu trả lời vào năm 1987, độc lập với nhau [@immerman1988; @szelepcsenyi1988]. Chỉ cần biết *số* đỉnh mà $s$ đi tới được là đủ. Nếu máy đã xác nhận được chừng ấy đỉnh khác nhau thì không còn đỉnh nào khác.

::: theorem thm:spcx-immerman-szelepcsenyi (Immerman và Szelepcsényi) {lean="none: Mathlib chưa có các lớp không gian"}
Cho $S$ là một hàm dựng được theo không gian với $S(n) \geq \log n$. Nếu $A \in \mathrm{NSPACE}(S)$ thì phần bù $\{0, 1\}^* \setminus A$ cũng thuộc $\mathrm{NSPACE}(S)$. Nói riêng, phần bù của mỗi tập trong $\mathrm{NL}$ thuộc $\mathrm{NL}$. Đây là [[immerman-szelepcsenyi-theorem|**định lý Immerman-Szelepcsényi**]].
:::

Ta viết $\mathrm{coNSPACE}(S)$ cho lớp các phần bù của các tập trong $\mathrm{NSPACE}(S)$, và $\mathrm{coNL}$ cho $\mathrm{coNSPACE}(\log n)$. Vậy định lý nói rằng $\mathrm{NSPACE}(S) = \mathrm{coNSPACE}(S)$ và $\mathrm{NL} = \mathrm{coNL}$.

## Số đỉnh của các tầng

Cho $G$ là một đồ thị có $V$ đỉnh và cho $s$ là một trong các đỉnh đó. Gọi $R_i$ là tập các đỉnh mà từ $s$ có một đường đi với không quá $i$ cạnh dẫn tới, và đặt $r_i = |R_i|$. Khi đó $r_0 = 1$, và $R_{V-1}$ chứa mọi đỉnh mà $s$ đi tới được. Phương pháp tìm $r_1$ từ $r_0$, rồi tìm $r_2$ từ $r_1$, và cứ thế tiếp tục. Đây là [[inductive-counting|**phép đếm quy nạp**]].

Nói rằng một máy không tất định tính một số nghĩa là gì? Một số nhánh có thể đoán sai. Ta yêu cầu như sau: mỗi nhánh hoặc kết thúc với số đúng, hoặc nhận ra một phép đoán sai và *bỏ cuộc*. Có ít nhất một nhánh không bỏ cuộc.

Giả sử máy biết $r_i$. Khi đó máy có thể đi qua mọi phần tử của $R_i$ như sau.

::: algorithm alg:spcx-walk (Mọi phần tử của $R_i$, từ số phần tử của tập này)
Đầu vào: một đồ thị, đỉnh $s$, các số $i$ và $r_i$. Mỗi nhánh xử lý đúng các phần tử của $R_i$, hoặc bỏ cuộc.

1. đặt $c = 0$
2. với mỗi đỉnh $u$ của đồ thị, theo thứ tự của các số hiệu:
3. $\quad$ đoán xem $u \in R_i$ hay không, và nếu đoán “không” thì chuyển sang đỉnh tiếp theo
4. $\quad$ đoán một đường đi từ $s$ với không quá $i$ cạnh, lần lượt từng đỉnh một, và bỏ cuộc nếu đường đi này không kết thúc tại $u$
5. $\quad$ cộng $1$ vào $c$ và xử lý $u$
6. nếu $c \neq r_i$: bỏ cuộc
:::

Máy chỉ đếm một đỉnh $u$ sau khi đã thấy một đường đi tới đỉnh đó. Vậy ở cuối, $c$ là số phần tử của một tập con nào đó của $R_i$. Nếu $c = r_i$ thì tập con này là cả tập $R_i$.

::: algorithm alg:spcx-next (Số đỉnh của tầng tiếp theo)
Đầu vào: một đồ thị, đỉnh $s$, các số $i$ và $r_i$. Đầu ra: $r_{i+1}$.

1. đặt $r = 0$
2. với mỗi đỉnh $v$ của đồ thị:
3. $\quad$ đi qua mọi phần tử $u$ của $R_i$ bằng @alg:spcx-walk, và xem có một $u$ nào đó mà $u = v$ hoặc có một cạnh từ $u$ tới $v$ hay không
4. $\quad$ nếu có: cộng $1$ vào $r$
5. trả về $r$
:::

Một đỉnh $v$ thuộc $R_{i+1}$ khi và chỉ khi $v$ thuộc $R_i$ hoặc có một cạnh từ một phần tử của $R_i$ dẫn tới $v$. Vậy phép kiểm tra ở dòng 3 đúng trên mỗi nhánh không bỏ cuộc.

::: proof
Giả sử $N$ quyết định $A$ trong không gian $c_0 \, S(n)$. Như trong chứng minh của @thm:spcx-savitch, ta viết các cấu hình của $N$ trên $x$ thành các từ có cùng một độ dài $m = O(S(n))$. Đồ thị $G_x$ có $V = 2^m$ đỉnh, và $s$ là cấu hình đầu. Một máy mới $N'$ phải chấp nhận $x$ khi và chỉ khi $s$ không đi tới được cấu hình chấp nhận nào.

*Máy $N'$.* Máy này đánh dấu $m$ ô và bắt đầu với $i = 0$ và $r_0 = 1$. Máy dùng @alg:spcx-next với $i = 0, 1, \dots, V - 2$ và mỗi lần chỉ giữ lại số mới. Vậy ở cuối máy có $r_{V-1}$. Sau đó máy đi thêm một lần nữa qua mọi phần tử của $R_{V-1}$ bằng @alg:spcx-walk. Nếu một trong các phần tử này là một cấu hình chấp nhận, máy bác bỏ. Nếu dòng cuối cùng của thuật toán đó không làm nhánh bỏ cuộc, máy chấp nhận. Bỏ cuộc có nghĩa là bác bỏ.

*Bất biến.* Trước mỗi vòng $i$, trên mỗi nhánh của $N'$ chưa bỏ cuộc, số nằm trong bộ nhớ là $r_i$. Khẳng định này đúng với $i = 0$. Nếu khẳng định đúng với $i$ thì mỗi lần đi qua $R_i$ trong vòng này xử lý đúng các phần tử của $R_i$ hoặc bỏ cuộc. Vậy vòng này tính được $r_{i+1}$ hoặc bỏ cuộc. Ngoài ra, có một nhánh không bao giờ bỏ cuộc: đó là nhánh đoán “có” đúng với các phần tử của $R_i$ và đoán được một đường đi đúng cho mỗi phần tử này.

*Câu trả lời.* Trên một nhánh không bỏ cuộc trong lần đi qua cuối cùng, $N'$ đã thấy đúng các đỉnh mà $s$ đi tới được. Nếu không có đỉnh nào trong số đó là cấu hình chấp nhận thì nhánh này chấp nhận. Nếu $x \in A$ thì có một đỉnh chấp nhận mà $s$ đi tới được. Vậy mỗi nhánh của $N'$ hoặc xử lý đỉnh này và bác bỏ, hoặc bỏ cuộc. Vậy $N'$ chấp nhận $x$ khi và chỉ khi $x \notin A$.

*Không gian.* Tại mọi thời điểm, bộ nhớ chứa các số $i$, $r_i$, $r$ và $c$, các đỉnh $v$ và $u$, đỉnh mà đường đi được đoán đang ở, và số cạnh của đường đi này. Đó là tám từ có không quá $m + 1$ chữ số. Đỉnh tiếp theo của đường đi là một trong không quá hai cấu hình kế tiếp của cấu hình hiện tại. Vậy không gian là $O(m) = O(S(n))$. Mọi vòng lặp đều hữu hạn, nên mọi nhánh đều dừng.
:::

Định lý này và định lý Savitch cũng đúng khi $S$ không dựng được theo không gian [@immerman1988]. Khi đó máy thử $s = 1, 2, 3, \dots$ và với mỗi $s$, bằng cùng phép đếm này, máy chỉ ra rằng $N$ đi tới, hoặc không đi tới, một cấu hình có nhiều hơn $s$ ô.

@fig:spcx-layers cho thấy các tập $R_i$ trong một đồ thị nhỏ.

::: figure fig:spcx-layers {fig=d14-spcx-layers width=0.8}
Một đồ thị có sáu đỉnh. Các đường nét đứt lần lượt bao quanh các đỉnh ở khoảng cách $0$, không quá $1$, không quá $2$ và không quá $3$ từ đỉnh $1$. Các số đỉnh là $r_0 = 1$, $r_1 = 3$, $r_2 = 4$ và $r_3 = 5$. Không có đường đi nào dẫn tới đỉnh $6$.
:::

::: example ex:spcx-layers (Sáu đỉnh)
Trong đồ thị ở @fig:spcx-layers, các số đỉnh là $1, 3, 4, 5, 5, 5$. Xét vòng tìm $r_2$ từ $r_1 = 3$. Với $v = 4$, máy đi qua các phần tử $1$, $2$, $3$ của $R_1$. Máy đoán “có” cho ba đỉnh này, với các đường đi $1$, rồi $1 \to 2$, rồi $1 \to 3$. Có một cạnh từ $2$ tới $4$, nên đỉnh $4$ được đếm. Với $v = 5$, máy lại đi qua đúng ba phần tử đó. Không phần tử nào có cạnh tới $5$, và $c = 3 = r_1$, nên máy chắc chắn rằng $5 \notin R_2$. Kết quả là $r_2 = 4$.

Một nhánh đoán “không” cho đỉnh $2$ và “không” cho đỉnh $3$ sẽ được $c = 1$ khi $v = 4$. Nếu không có phép so sánh với $r_1$, nhánh này sẽ nói rằng $4 \notin R_2$, và đó là điều sai. Nhờ có phép so sánh, nhánh này bỏ cuộc.

Cuối cùng $r_5 = 5$, và máy xác nhận các đỉnh từ $1$ đến $5$. Vậy không có đường đi nào từ $1$ tới $6$.
:::

Hàm `Next` trong `examples/D14/space` là @alg:spcx-next, với các phép đoán được cho dưới dạng một đối số. Một phép kiểm thử đưa cho hàm này nhiều phép đoán sai, và mỗi lần như vậy hàm trả về số đúng hoặc bỏ cuộc.

## Những gì không chuyển sang được

Đối với thời gian, lập luận này không còn dùng được. Một máy chạy trong thời gian đa thức không thể đi qua tất cả $2^m$ cấu hình. Vậy ta không biết thêm được gì về $\mathrm{NP}$ và $\mathrm{coNP}$.

::: check chk:spcx-counting
1. Trong @alg:spcx-walk, một nhánh đoán “có” cho một đỉnh không thuộc $R_i$. Điều gì xảy ra?
2. Vì sao máy bắt đầu lại từ $u = 1$ với mỗi đỉnh mới $v$? Máy có thể giữ danh sách các phần tử của $R_i$ hay không?
3. Trong đồ thị ở @fig:spcx-layers, tính các số $r_0, r_1, \dots$ với đỉnh xuất phát $s = 4$.
:::
