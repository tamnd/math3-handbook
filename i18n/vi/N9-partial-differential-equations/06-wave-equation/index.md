---
title: "Phương trình sóng: các công thức của d'Alembert, Kirchhoff và Poisson"
source: content/N9-partial-differential-equations/06-wave-equation/index.md
source_hash: "07d57278"
translator: agent
reviewed_by: ""
---

Hãy kéo một dây đàn ghi ta lệch ra tại một điểm rồi buông tay. Một lát sau dây có hình dạng gì? Nhiều người vẽ một cung trơn đung đưa lên xuống. Câu trả lời nằm ở @fig:pwv-opening: tại mỗi thời điểm, dây gồm những đoạn thẳng, và một đoạn thẳng mới dài ra giữa hai góc chạy xa nhau.

::: figure fig:pwv-opening {fig=n9-pwv-opening width=0.9}
Một dây trên $[0, 1]$ với hai đầu cố định và tốc độ sóng $c = 1$. Tại $t = 0$, dây được kéo lên độ cao $1$ tại $x = \frac14$ và bắt đầu từ trạng thái nghỉ. Các độ cao được vẽ lớn hơn thực tế, và đường nét đứt là hình dạng tại $t = 0$. Các hình dạng tại bốn thời điểm được tính từ @prop:pwv-reflection.
:::

Chương này giải [[wave-equation|phương trình sóng]] $u_{tt} = c^2 \Delta u$ bằng các công thức. Trên một đường thẳng, nghiệm là tổng của hai sóng chạy sang trái và sang phải. Trong $\mathbb{R}^3$, trung bình của $u$ trên các mặt cầu, nhân với bán kính, tuân theo phương trình của một dây, và điều này cho giá trị của $u$ tại mỗi điểm. Công thức cho $\mathbb{R}^2$ suy ra từ công thức cho $\mathbb{R}^3$.

Có hai sự kiện không có điều tương tự đối với nhiệt. Tín hiệu có tốc độ hữu hạn: giá trị tại $(x, t)$ chỉ phụ thuộc vào dữ kiện ở khoảng cách không quá $ct$ tính từ $x$. Ngoài ra, sóng trong không gian ba chiều đi qua rồi để lại sự im lặng phía sau. Bạn vỗ tay, và một người ở xa nghe thấy một tiếng ngắn. Trong một thế giới hai chiều, âm thanh đó sẽ không bao giờ dứt.

## Mục tiêu

Sau chương này bạn có thể:

- giải phương trình sóng trên một đường thẳng, trên một nửa đường thẳng và trên một khoảng;
- tìm dữ kiện mà giá trị tại một điểm phụ thuộc vào, và các điểm mà một nhiễu động có thể tới được;
- dùng trung bình cầu để đưa phương trình sóng trong $\mathbb{R}^3$ về phương trình của một dây;
- giải phương trình sóng trong $\mathbb{R}^3$ và trong $\mathbb{R}^2$ với dữ kiện trơn, và chứng minh rằng nghiệm là duy nhất;
- giải thích vì sao một âm thanh trong $\mathbb{R}^3$ có điểm kết thúc rõ ràng, còn một sóng trong $\mathbb{R}^2$ có một cái đuôi;
- chỉ ra một sóng có thể lớn lên tại một tiêu điểm như thế nào, và chứng minh rằng nó giảm như $\frac1t$ trong $\mathbb{R}^3$;
- thêm một nguồn vào phương trình;
- tính sóng bằng lược đồ nhảy cóc, và nói khi nào lược đồ này ổn định.

## Kiến thức cần có

Từ Chương 1 và Chương 2 bạn cần phương trình của một dây (@eq:pcl-wave) và phương trình vận chuyển (@prop:pfo-source). Từ Chương 3 bạn cần trung bình cầu (@def:plp-spherical-mean, @lem:plp-mean-derivative), và từ Chương 5 bạn cần nguyên lý Duhamel (@def:pht-duhamel). Mục về lược đồ nhảy cóc dùng số Courant (@def:pfo-upwind). Từ N6 bạn cần tọa độ cực, định lý hội tụ bị trội và tích phân phụ thuộc tham số (@thm:cvar-polar, @thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative), và từ N8 bạn cần đẳng thức Parseval (@thm:ltwo-parseval-fejer).

Trong chương này, $x$ là một điểm của $\mathbb{R}^n$, $t$ là thời gian, còn $\Delta$ và $\nabla$ chỉ tác động theo $x$. Ở đây $g$ là giá trị ban đầu và $h$ là vận tốc ban đầu, nên $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$. N8 viết $f$ và $g$ cho hai hàm này. Tốc độ của sóng là $c > 0$. Câu “lớp $C^2$ trên $\mathbb{R}^n \times [0, \infty)$” có nghĩa là mọi đạo hàm của $u$ đến cấp $2$ tồn tại khi $t > 0$ và thác triển được thành các hàm liên tục khi $t \ge 0$. Ta viết $B(x, r)$ cho hình cầu mở, $\partial B(x, r)$ cho mặt cầu của nó, và $M_u(x, r)$ cho trung bình của $u$ trên mặt cầu này. Các hàm đều là hàm thực.
