---
title: "Luật bảo toàn, sóng xung kích và nghiệm entropy"
source: content/N9-partial-differential-equations/10-conservation-laws/index.md
source_hash: "96e2e9f2"
translator: agent
reviewed_by: ""
---

Các ô tô chạy về phía một đèn giao thông trên một con đường chỉ có một làn xe. Đèn chuyển sang đỏ. Xe đầu tiên dừng lại, xe tiếp theo dừng sau nó, và một hàng xe dài dần ra. Không xe nào đi lùi, nhưng cuối hàng xe thì có: nó chạy ngược về phía những xe đang tới. Khi đèn chuyển sang xanh, một tín hiệu thứ hai chạy ngược qua hàng xe, và các xe lần lượt khởi hành. @fig:pcs-opening cho thấy đường đi của các xe.

::: figure fig:pcs-opening {fig=n9-pcs-opening width=0.85}
Đường đi của các xe trong mô hình của @sec:pcs-opening, với vị trí $x$ theo chiều ngang và thời gian $t$ theo chiều đứng. Đèn tại $x = 0$ màu đỏ khi $0 < t < 3$ (đoạn thẳng đậm). Các xe tới với mật độ bằng $\frac14$ giá trị lớn nhất của nó, và với tốc độ $\frac34$. Cuối hàng xe lùi về phía sau với tốc độ $\frac14$ (đường đậm bên trái), cho tới điểm $(-1, 4)$, nơi xe cuối cùng của hàng khởi hành. Sau điểm đó, đường đậm là đường cong $x = \frac12 (t - 3) - \frac32 \sqrt{t - 3}$.
:::

Ở cuối hàng xe, mật độ xe có một bước nhảy. Phương trình của dòng giao thông, $u_t + f(u)_x = 0$, chứa các đạo hàm, nhưng tại một bước nhảy thì không có đạo hàm nào. Vậy phương trình cần một khái niệm nghiệm rộng hơn, và chương này tìm ra khái niệm đúng.

Ý tưởng đầu tiên là thử phương trình với các hàm trơn. Cách này cho tốc độ của một bước nhảy, nhưng nó cho phép quá nhiều nghiệm với cùng một dữ kiện. Một độ nhớt nhỏ, thứ mà mọi chất lưu thực đều có, chọn ra một nghiệm trong số đó. Sự lựa chọn này có thể viết thành một họ bất đẳng thức. Chúng dẫn tới định lý trung tâm của chương: hai nghiệm không bao giờ rời xa nhau theo trung bình. Với $f$ lồi, nghiệm được cho bởi một công thức dạng cực tiểu, chính là công thức của Chương 9.

## Mục tiêu

Sau chương này bạn có thể:

- viết một phương trình cân bằng trên đường thẳng thành một luật bảo toàn;
- tìm tốc độ của một bước nhảy, và kiểm tra xem một hàm có bước nhảy có phải là nghiệm hay không;
- quyết định những bước nhảy nào được phép, với $f$ lồi, lõm và tổng quát;
- chứng minh rằng nghiệm là duy nhất và phụ thuộc liên tục vào dữ kiện;
- giải bài toán Riemann, và theo dõi các sóng xung kích gặp nhau hoặc gặp một quạt;
- tính nghiệm với $f$ lồi từ một cực tiểu, và mô tả nó sau thời gian dài;
- giải thích bằng một công thức tường minh cách một độ nhớt nhỏ dẫn tới một sóng xung kích;
- lập trình một lược đồ làm các sóng xung kích di chuyển với tốc độ đúng.

## Kiến thức cần có

Từ Chương 2 bạn cần thời điểm vỡ (@thm:pfo-breaking) và lược đồ ngược gió (@sec:pfo-upwind). Từ Chương 5 bạn cần nghiệm của bài toán Cauchy cho phương trình truyền nhiệt (@thm:pht-cauchy). Từ Chương 9 bạn cần công thức Hopf-Lax (@thm:phj-hopf-lax) cùng hàm $L$ (@prop:phj-duality) và định lý Rademacher (@prop:phj-rademacher).

Các chứng minh trong @sec:pcs-contraction và @sec:pcs-lax-oleinik dùng tích phân Lebesgue của N6. Cụ thể là định lý Fubini (@thm:fub-fubini), định lý hội tụ bị trội (@thm:mct-dominated) và các điểm Lebesgue (@thm:ldiff-lebesgue-differentiation). Chúng cũng dùng tính liên tục của phép tịnh tiến trong $L^1$ (@prop:lsp-translation) và [[mollifier|các hàm làm trơn]] (@prop:lsp-mollify).

Mọi hàm đều là hàm thực, và chỉ có một biến không gian $x$. Một *hàm thử* trên một tập mở $D$ của mặt phẳng $(x, t)$ là một hàm lớp $C^1$ có giá compact nằm trong $D$. Ta viết $\iint$ cho tích phân theo mọi $x$ và mọi $t > 0$. Với một hàm bị chặn thỏa mãn $|u| \le B$ và một thông lượng $f \in C^1(\mathbb{R})$, số
$$ M = \max_{|w| \le B} |f'(w)| $$ {#eq:pcs-speed-bound}
là một hằng số Lipschitz của $f$ trên $[-B, B]$. Nó sẽ là tốc độ lớn nhất.
