---
title: "Chơi giả tưởng, và những gì tiếp theo"
source: content/C21-game-theory/02-zero-sum-games/08-zsum-next.md
source_hash: "bfaef80c"
translator: agent
reviewed_by: ""
---

Các chứng minh của chương này cho thấy các chiến lược tối ưu tồn tại. Liệu hai người chơi có tìm được chúng bằng cách chơi trò chơi hết lần này đến lần khác, và mỗi lần đáp lại các nước đi đã qua của người kia không? G. W. Brown đề xuất một quy trình như vậy trong một báo cáo của RAND Corporation năm 1949, như một cách để giải một trò chơi [@daskalakispan2014]. Ta trình bày nó ở dạng đồng thời của bài báo đó.

::: definition def:zsum-fictitious-play (Chơi giả tưởng) {lean="none: không dự định nối với Lean"}
Cho $A$ là một ma trận cỡ $m \times n$. Trong **chơi giả tưởng**, ở mỗi bước $t = 1, 2, \dots$, người chơi 1 chọn một hàng $i_t$ và người chơi 2 chọn một cột $j_t$. Ở $t = 1$, các lựa chọn là tùy ý. Sau bước $t$, cho $x(t) = \frac1t \sum_{\tau \le t} e_{i_\tau} \in \Delta_m$ và $y(t) = \frac1t \sum_{\tau \le t} e_{j_\tau} \in \Delta_n$ là các hỗn hợp thực nghiệm. Khi đó mỗi người chơi chọn một phản ứng tốt nhất thuần với hỗn hợp của người kia:
$$ i_{t + 1} \in \operatorname*{arg\,max}_i \, e_i^{\mathsf T} A \, y(t) , \qquad j_{t + 1} \in \operatorname*{arg\,min}_j \, x(t)^{\mathsf T} A \, e_j . $$
:::

Theo @eq:zsum-pure-reply, $\min_j x(t)^{\mathsf T} A e_j$ là lượng mà $x(t)$ bảo đảm cho người chơi 1, và $\max_i e_i^{\mathsf T} A y(t)$ là mức cao nhất mà $y(t)$ để người chơi 1 nhận được. Số thứ nhất không quá $\mathrm{val}(A)$ và số thứ hai ít nhất bằng $\mathrm{val}(A)$, nên hiệu của chúng
$$ f_A(t) = \max_i e_i^{\mathsf T} A \, y(t) - \min_j x(t)^{\mathsf T} A \, e_j \ge 0 $$
đo khoảng cách từ cặp $(x(t), y(t))$ đến một điểm yên ngựa. Các người chơi không biết $\mathrm{val}(A)$; mỗi người chỉ đếm các nước đi của người kia.

::: proposition prop:zsum-robinson (Robinson) {lean="none: không dự định nối với Lean"}
Với mọi ma trận $A$ và mọi cách chọn khi có nhiều phản ứng tốt nhất ngang nhau, $f_A(t) \to 0$ khi $t \to \infty$. Vậy $\min_j x(t)^{\mathsf T} A e_j$, $x(t)^{\mathsf T} A y(t)$ và $\max_i e_i^{\mathsf T} A y(t)$ đều hội tụ đến $\mathrm{val}(A)$.
:::

Robinson chứng minh khẳng định thứ nhất trong bài "An iterative method of solving a game" [@robinson1951]. Ta phát biểu nó theo dạng của [@daskalakispan2014], và ta không chứng minh nó ở đây. Khẳng định thứ hai suy ra từ khẳng định thứ nhất, vì ba số đó xếp theo thứ tự này và $\mathrm{val}(A)$ nằm giữa hai số ngoài cùng. @exr:zsum-fictitious-limits chứng minh rằng mọi điểm giới hạn của $(x(t), y(t))$ đều là một điểm yên ngựa. @fig:zsum-fictitious-play vẽ đường đi của các hỗn hợp trong trò khớp đồng xu. Đường đi này quay quanh điểm yên ngựa $(\frac12, \frac12)$ và chậm chạp tiến lại gần nó.

::: figure fig:zsum-fictitious-play {fig=c21-zsum-fictitious-play width=0.6}
Chơi giả tưởng trong trò khớp đồng xu qua 300 bước, bắt đầu từ Ngửa và Ngửa, và khi có nhiều lựa chọn ngang nhau thì chọn chiến lược thứ nhất. Đường đi nối các điểm $(x_1(t), y_1(t))$, tức là các tỉ lệ mặt ngửa. Nó bắt đầu ở góc $(1, 1)$ và quay theo chiều kim đồng hồ quanh $(\frac12, \frac12)$, theo các vòng chậm chạp tiến lại gần hơn.
:::

Hội tụ nhanh đến mức nào? Daskalakis và Pan cho biết rằng phép quy nạp của Robinson, mỗi lần bỏ đi một hàng hoặc một cột, cho tốc độ $f_A(t) = O(t^{-1/(m + n - 2)})$, và rằng năm 1959 Karlin đã phỏng đoán tốc độ $O(t^{-1/2})$ cho mọi trò chơi [@daskalakispan2014]. Định lý của họ bác bỏ phỏng đoán này ở dạng mạnh, trong đó các lựa chọn ngang nhau có thể được phân xử theo bất kỳ cách nào: với $A = I_n$ là ma trận đơn vị và mọi $n \ge 2$, chơi giả tưởng có thể hội tụ với tốc độ $\Theta(t^{-1/n})$. Trò chơi $I_n$ là trò trốn tìm với $n$ hộp và $d_i = 1$, với giá trị $1/n$. Bài báo không giải quyết dạng yếu, trong đó các lựa chọn ngang nhau được phân xử theo thứ tự từ điển hoặc một cách ngẫu nhiên.

Mục 8.5 chứng minh @thm:zsum-minimax lần thứ ba, bằng các quy tắc học có độ hối tiếc nhỏ. Chương 3 rời khỏi các trò chơi tổng bằng không. Khi lợi ích của các người chơi không đối nghịch nhau, không có giá trị, và sự tồn tại của một cân bằng cần đến các định lý điểm bất động của Brouwer và Kakutani thay cho phép tách các tập lồi.

::: check chk:zsum-next
1. Trong trò khớp đồng xu, bắt đầu với Ngửa và Ngửa, và khi có nhiều lựa chọn ngang nhau thì chọn chiến lược thứ nhất. Tìm $i_2$, $j_2$ và $f_A(2)$.
2. Vì sao $f_A(t) \ge 0$ với mọi $t$?
:::
