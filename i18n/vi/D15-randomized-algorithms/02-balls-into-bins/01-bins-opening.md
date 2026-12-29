---
title: "Hai mươi ba người"
source: content/D15-randomized-algorithms/02-balls-into-bins/01-bins-opening.md
source_hash: "55fc056d"
translator: agent
reviewed_by: ""
---

Hai mươi ba người gặp nhau trong một căn phòng. Mỗi ngày sinh là một trong $365$ ngày, mọi ngày có khả năng như nhau, và các ngày sinh độc lập. Khi đó xác suất để có hai người trong số họ trùng ngày sinh là $0.5073$. Với $22$ người, xác suất này là $0.4757$. Vậy $23$ là nhóm nhỏ nhất mà trong đó việc có trùng ngày sinh dễ xảy ra hơn là không. Trong D1, Chương 15, @prop:birthday cho giá trị chính xác. Xác suất để $k$ người có $k$ ngày sinh khác nhau là

$$ q_k = \prod_{i=0}^{k-1} \Bigl(1 - \frac{i}{365}\Bigr) \le \exp\Bigl(-\frac{k(k-1)}{730}\Bigr) . $$ {#eq:bins-birthday}

Với $k = 23$, tích này là $0.4927$, và cận là $e^{-506/730} = 0.5000$. Cận bằng $\frac{1}{2}$ khi $k(k-1) = 730 \ln 2$, và điều này xảy ra gần $k = 23$. @fig:bins-birthday vẽ xác suất chính xác $1 - q_k$ và đường cong $1 - \exp(-k(k-1)/730)$. Hai thứ này gần nhau, vì $1 - x$ gần $e^{-x}$ khi $x$ nhỏ.

::: figure fig:bins-birthday {fig=d15-bins-birthday width=0.85}
Xác suất $1 - q_k$ để hai người trong $k$ người trùng ngày sinh, với $k = 1, \dots, 60$ (các chấm), và đường cong $1 - \exp(-k(k-1)/730)$ từ cận của @eq:bins-birthday (nét đứt). Các đoạn thẳng nét đứt đánh dấu $k = 23$, nơi xác suất là $0.5073$.
:::

Cùng phép đếm này quan trọng trong mật mã học. Một hàm băm có $N$ giá trị cho hai đầu vào có cùng giá trị sau khoảng $\sqrt{N}$ đầu vào ngẫu nhiên. Cuốn C9 Mật mã học gọi đó là tấn công ngày sinh.

Bây giờ hãy cho mỗi người một viên bi và mỗi ngày một hộp. Một người sinh vào ngày $j$ là một viên bi trong hộp $j$. Hai người trùng ngày sinh là một hộp có hai viên bi. Chương này hỏi một câu mạnh hơn: hộp đầy nhất chứa bao nhiêu viên bi?

::: definition def:bins-model (Bỏ bi vào hộp) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $m \ge 0$ và $n \ge 1$ là các số nguyên. Trong **mô hình bỏ bi vào hộp**, $m$ viên bi được bỏ lần lượt từng viên vào $n$ hộp. Mỗi viên bi đi vào một hộp được chọn ngẫu nhiên đều trong $n$ hộp, và các lựa chọn của $m$ viên bi độc lập. Tải $X_j$ của hộp $j$ là số viên bi trong hộp đó, nên $X_1 + \dots + X_n = m$. **Tải lớn nhất** là tải của hộp có nhiều bi nhất, $\max_j X_j$.
:::

Mỗi viên bi ở trong hộp $j$ với xác suất $\frac{1}{n}$, độc lập với các viên bi khác. Vậy tải $X_j$ có [[binomial-distribution|phân phối nhị thức]] $\operatorname{Bin}(m, \frac{1}{n})$, với trung bình $\frac{m}{n}$. Các tải không độc lập, vì tổng của chúng là $m$. Trong chương này, $m$ luôn là số viên bi và $n$ là số hộp. Mỗi phát biểu nêu lại $m$ và $n$ của nó.

Mô hình này xuất hiện ở nhiều nơi. Trong một [[hash-table|bảng băm]] với nối chuỗi (D12, Chương 4), các khóa là các viên bi và các ô là các hộp, nên chuỗi dài nhất là tải lớn nhất. Khi một cụm máy chủ gửi mỗi công việc tới một máy chủ ngẫu nhiên, các công việc là các viên bi và các máy chủ là các hộp. Khi đó tải lớn nhất là khối lượng công việc của máy chủ bận nhất.

Bỏ $n = 1000$ viên bi vào $1000$ hộp. Tải trung bình là $1$. Hộp đầy nhất đầy đến mức nào? Hãy đoán trước khi đọc tiếp. Trong một lần chạy, $367$ hộp vẫn rỗng, $369$ hộp nhận một viên bi, $181$ hộp nhận hai viên, $66$ hộp nhận ba viên, $14$ hộp nhận bốn viên và $3$ hộp nhận năm viên. Vậy tải lớn nhất là $5$. Sau đó chúng tôi bỏ lại các viên bi theo một quy tắc khác. Mỗi viên bi nhìn hai hộp ngẫu nhiên và đi vào hộp có ít bi hơn. Lần này tải lớn nhất là $3$. @fig:bins-loads cho thấy hai lần chạy.

::: figure fig:bins-loads {fig=d15-bins-loads width=0.8}
Số hộp ứng với mỗi tải sau khi $1000$ viên bi được bỏ vào $1000$ hộp. Một lần chạy dùng một hộp ngẫu nhiên cho mỗi viên bi. Lần chạy kia dùng hai hộp ngẫu nhiên cho mỗi viên bi, và viên bi đi vào hộp có ít bi hơn. Chương trình vẽ cả hai lần chạy bằng bộ sinh `random.Random(2026)` của Python. Tải lớn nhất là $5$ với một lựa chọn và $3$ với hai lựa chọn.
:::

Chương này giải thích cả hai con số. Với một lựa chọn, tải lớn nhất vào khoảng $\ln n/\ln \ln n$. @sec:bins-max-load chứng minh một cận trên có cùng bậc này, và @sec:bins-poisson chứng minh cận dưới. Với hai lựa chọn, tải lớn nhất vào khoảng $\ln \ln n/\ln 2$, theo @sec:bins-two-choices. Với $n = 10^3$, hai số này là $3.574$ và $2.788$. Chúng chỉ là các số hạng chính, nên các lần chạy ở trên cho kết quả lớn hơn một chút.

Các công cụ đến trước. @sec:bins-chernoff chứng minh cận Chernoff cho các tổng của các đồng xu độc lập, ở dạng cần dùng khi trung bình nhỏ. @sec:bins-median dùng một cận liên quan để làm cho một ước lượng đáng tin bằng trung vị của một vài bản sao. @sec:bins-max-load và @sec:bins-poisson chặn tải lớn nhất từ phía trên và từ phía dưới, và mục thứ hai cần xấp xỉ Poisson. @sec:bins-empty đếm các hộp rỗng và số viên bi cần để mọi hộp đều có bi. @sec:bins-two-choices chứng minh cận cho hai lựa chọn bằng quy nạp theo tầng, và @sec:bins-known phát biểu các kết quả chặt hơn đã biết.

::: check chk:bins-opening

1. Một căn phòng có $23$ người. Có bao nhiêu cặp người, và số cặp trùng ngày sinh kỳ vọng là bao nhiêu?
2. Trong @def:bins-model với $m$ viên bi và $n$ hộp, phân phối của tải $X_1$ là gì? Trung bình của nó là bao nhiêu?
3. Chứng minh rằng các tải của $m = 1$ viên bi trong $n = 2$ hộp không độc lập.
:::
