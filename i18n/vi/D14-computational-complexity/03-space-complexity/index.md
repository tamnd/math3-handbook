---
title: "Không gian: định lý Savitch và định lý Immerman-Szelepcsényi"
source: content/D14-computational-complexity/03-space-complexity/index.md
source_hash: "9d8dc3a3"
translator: agent
reviewed_by: ""
---

Bạn đang đứng trong mê cung ở @fig:spcx-maze và muốn biết có lối đi nào tới lối ra hay không. Phương pháp thông thường đặt một dấu vào mỗi phòng mà bạn đã thấy. Phương pháp này không bao giờ đi hai lần qua cùng một phần của mê cung, nhưng cần số dấu nhiều bằng số phòng.

::: figure fig:spcx-maze {fig=d14-spcx-maze width=0.95}
Một mê cung có $96$ phòng. Bên trái, một phép tìm kiếm từ phòng $s$ đã đánh dấu $60$ phòng khi tìm thấy lối ra $t$. Bên phải, lối đi ngắn nhất từ $s$ tới $t$ có $24$ bước. Vòng tròn nhỏ là phòng ở giữa lối đi, sau $12$ bước.
:::

Bây giờ giả sử bạn không có dấu nào, chỉ có một tờ giấy nhỏ và nhiều thời gian tùy ý. Bộ nhớ khác với thời gian, vì bộ nhớ có thể được dùng lại. Chương này cho thấy ta có thể đi xa đến đâu nhờ điều đó.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các lớp $\mathrm{SPACE}(S)$ và $\mathrm{NSPACE}(S)$, và so sánh chúng với các lớp thời gian nhờ đồ thị cấu hình;
- chứng minh định lý phân cấp không gian;
- lập hợp thành của hai hàm trong không gian lôgarit;
- chứng minh định lý Savitch và định lý Immerman-Szelepcsényi;
- chứng minh rằng một bài toán là NL-đầy đủ hoặc PSPACE-đầy đủ;
- tính giá trị của một cây với các thanh ghi đang được dùng cho việc khác;
- chứng minh định lý Williams, theo đó thời gian $T$ chỉ cần không gian cỡ $\sqrt{T \log T}$.

## Kiến thức cần có

Bạn cần các máy, các đồng hồ và định lý phân cấp thời gian của Chương 1 (@sec:tihi-machines đến @sec:tihi-ntime). Từ D12 bạn cần tính NP-đầy đủ (Chương 11). @sec:spcx-tqbf dùng các công thức mệnh đề (F2), và @sec:spcx-tree dùng các số modulo một số nguyên tố (F1, Chương 9).
