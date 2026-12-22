---
title: Tính chất quỹ đạo của chuyển động Brown
source: content/P4-stochastic-processes/11-brownian-paths/index.md
source_hash: "9f350986"
translator: agent
reviewed_by: ""
---

Hãy lấy một quỹ đạo Brown và phóng to nó. Theo phép co giãn $c^{-1/2} B_{ct}$, hình ảnh có cùng một phân phối ở mọi độ phóng đại. @fig:bpth-opening phóng to một quỹ đạo mô phỏng tại chỗ nó chuyển động nhanh nhất, và ở đó quỹ đạo leo lên cao hơn nhiều so với một mảnh điển hình có cùng độ dài.

::: figure fig:bpth-opening {fig=p4-bpth-opening width=1.0 panels=3}
Một quỹ đạo mô phỏng với $2^{20}$ bước, từ hạt giống numpy $4$, trên ba cửa sổ có độ dài (a) $1$, (b) $2^{-6}$ và (c) $2^{-12}$. Mỗi cửa sổ nằm trong cửa sổ trước nó, tại dải màu xám. Số $u$ là phần của cửa sổ đã trôi qua, và độ cao được đo theo đơn vị là căn bậc hai của độ dài cửa sổ. Cửa sổ (c) bắt đầu tại thời điểm có số gia lớn nhất trên khoảng thời gian $2^{-12}$, và số gia này bằng $4.55$ đơn vị. Mọi ô có cùng các trục.
:::

Số gia lớn nhất lớn đến đâu? Trong một thời gian dài, quỹ đạo đi xa đến đâu? Các không điểm và các cực đại của nó nằm ở đâu? Theo @cor:bmc-holder, các quỹ đạo có mọi bậc Hölder nhỏ hơn $\frac12$, và theo @prop:bmc-half, chúng không có bậc $\frac12$ trên bất kỳ khoảng nào. Chương này đưa ra các câu trả lời chính xác tại ranh giới đó.

Phần lớn các chứng minh dùng cùng ba công cụ. Các số gia trên các khoảng rời nhau thì độc lập, và điều này cho các cận dưới qua bổ đề Borel-Cantelli thứ hai. Đuôi Gauss cho các cận trên qua bổ đề thứ nhất. Cuối cùng, một biến cố chỉ phụ thuộc vào khoảnh khắc đầu tiên của quỹ đạo thì có xác suất $0$ hoặc $1$.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go, còn các chương trình vẽ hình dùng bộ sinh của numpy. Logarit $\log$ là logarit tự nhiên.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng chuyển động Brown bắt đầu lại tại một thời điểm cố định, ngay cả khi được nhìn trước một khoảnh khắc vào tương lai, rồi suy ra một luật 0-1;
- phát biểu và chứng minh môđun liên tục chính xác của Lévy trên $[0, 1]$;
- phát biểu và chứng minh luật logarit lặp tại các thời điểm lớn, rồi chuyển nó sang các thời điểm nhỏ bằng phép nghịch đảo thời gian;
- đi từ đếm được thời điểm đến mọi thời điểm, và chỉ ra chỗ bước này thất bại;
- chứng tỏ rằng các cực đại địa phương là ngặt và nằm trù mật, và rằng tập không điểm đóng, không bị chặn và có độ đo Lebesgue bằng 0;
- giải thích vì sao $\int B \, dB$ không phải là một tích phân Stieltjes theo quỹ đạo.

## Kiến thức cần có

Từ P1 bạn cần hai bổ đề Borel-Cantelli (Chương 2). Từ P3 bạn cần tính độc lập của các σ-đại số (Chương 3) và bất đẳng thức Lévy cho tổng (Chương 4). Từ P3 bạn còn cần chuyển động Brown cùng các tính bất biến và biến phân bậc hai của nó (Chương 13). Từ N6 bạn cần định lý Tonelli, và từ N3 bạn cần tích phân Riemann-Stieltjes. Chương 10 có các bậc Hölder của các quỹ đạo (@cor:bmc-holder). Một số bài tập còn dùng kỳ vọng có điều kiện (P3, Chương 9), định lý Lebesgue về hàm đơn điệu (N6) và cận của hệ số nhị thức trung tâm (P1, Chương 12).
