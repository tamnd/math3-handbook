---
title: "Bước ngẫu nhiên trên đồ thị: thời gian chạm, thời gian phủ và mạng điện"
source: content/D15-randomized-algorithms/05-random-walks-electrical/index.md
source_hash: "1b95b11a"
translator: agent
reviewed_by: ""
---

Một người đi bộ đứng ở một đỉnh của một đồ thị. Ở mỗi bước, người đó đi tới một đỉnh kề được chọn ngẫu nhiên. Mất bao lâu để tới một đỉnh cho trước, và mất bao lâu để thăm mọi đỉnh? Hãy đặt một điện trở một ôm trên mỗi cạnh và nối một bộ pin. Các điện thế và các dòng điện cho biết các thời gian chạm của bước ngẫu nhiên. Chẳng hạn, thời gian trung bình để đi từ $u$ tới $v$ rồi trở về bằng $2m$ lần điện trở giữa $u$ và $v$, trong đó $m$ là số cạnh.

::: figure fig:rwg-c4 {fig=d15-rwg-c4 width=0.8}
Bên trái: chu trình $C_4$, với số bước trung bình từ mỗi đỉnh tới đỉnh $2$. Bên phải: cùng chu trình đó với dây cung từ $0$ tới $2$, được tô màu, và các số trung bình mới.
:::

Các bước ngẫu nhiên cũng là các thuật toán. Một bước ngẫu nhiên lật các biến của những mệnh đề tuyển sai thì giải được 2-SAT, và khi được khởi động lại nhiều lần, nó giải 3-SAT trong thời gian khoảng $(4/3)^n$. Các bước ngẫu nhiên cũng rút được các cây khung phân phối đều, bằng thuật toán của Aldous và Broder và thuật toán của Wilson.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính thời gian chạm, thời gian khứ hồi và thời gian phủ của các đồ thị nhỏ, và phân phối dừng $d(v)/2m$;
- tính điện trở hiệu dụng bằng các quy tắc mắc nối tiếp và mắc song song và bằng ma trận Laplace;
- chứng minh nguyên lý Thomson, và dùng nó để chặn các điện trở;
- chứng minh rằng thời gian khứ hồi là $2mR(u, v)$, và chặn thời gian phủ bằng nó;
- phân tích các bước ngẫu nhiên cho 2-SAT và $k$-SAT;
- chứng minh rằng thuật toán của Aldous và Broder và thuật toán của Wilson cho các cây khung phân phối đều.

## Kiến thức cần có

Từ P1, Chương 12, bạn cần [[simple-random-walk|bước ngẫu nhiên đơn giản]], [[stationary-distribution|phân phối dừng]] cùng sự tồn tại và tính duy nhất của nó (@thm:stationary-exists-unique), [[detailed-balance|cân bằng chi tiết]] (@prop:detailed-balance-stationary), đuôi hình học của thời điểm chạm (@lem:markov-geometric-tail) và phân tích bước đầu (@thm:first-step-analysis). Từ P4, Chương 2, bạn cần [[hitting-time|thời điểm chạm]] (@def:cmc-hitting-time) và thời gian quay lại của một xích hồi quy dương (@thm:cmc-positive-recurrence). Từ P4, Chương 3, bạn cần các [[harmonic-function-chain|hàm điều hòa]] của một xích (@def:drift-harmonic). Từ P3, bạn cần [[stopping-time|thời điểm dừng]], [[martingale|martingale]] và định lý dừng tùy chọn (@thm:mart-optional-stopping) của Chương 10, và tính Markov mạnh (@thm:mkv-strong-markov) của Chương 12.

Từ A1, bạn cần [[graph-laplacian|ma trận Laplace]] của một đồ thị (Chương 9) và định lý hạng và số khuyết (@thm:rank-nullity-maps). Từ D1, bạn cần [[spanning-tree|cây khung]] cùng công thức Cayley (@thm:cayley-formula) và bài toán người sưu tầm phiếu (@prop:coupon-collector). D3, Chương 10 cho định lý ma trận-cây (@thm:gmx-matrix-tree). @sec:rwg-sat dùng các công thức ở [[cnf-sat|dạng chuẩn hội]] từ D12, Chương 12. Từ Chương 1, bạn cần ý tưởng về một thuật toán ngẫu nhiên hóa có sai số một phía.
