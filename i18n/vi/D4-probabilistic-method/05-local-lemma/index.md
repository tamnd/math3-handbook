---
title: Bổ đề địa phương Lovász
source: content/D4-probabilistic-method/05-local-lemma/index.md
source_hash: "c42e9526"
translator: agent
reviewed_by: ""
---

Đặt 24 điểm trên một đường tròn và cắt đường tròn thành 8 khối, mỗi khối gồm 4 điểm liên tiếp. Mỗi khối có chung một điểm với khối đứng trước nó và một điểm với khối đứng sau nó. Tô mỗi điểm bằng một trong hai màu một cách ngẫu nhiên. Một khối chỉ có một màu với xác suất $2 \cdot 2^{-4} = 1/8$, nên cận hợp cho $8 \cdot 1/8 = 1$ và không chứng minh được gì. Nhưng mỗi khối chỉ gặp hai khối khác, và các khối ở xa nhau không tác động lên nhau. Chương này biến những thông tin địa phương như vậy thành một chứng minh rằng có một cách tô tốt, và thành một thuật toán tìm ra nó.

::: figure fig:lll-opening {fig=d4-lll-opening width=1}
Siêu đồ thị 4-đều có 24 đỉnh $0, \dots, 23$ trên một đường tròn và 8 cạnh $E_1, \dots, E_8$, với $E_i = \{3i - 3, \dots, 3i\}$ modulo 24. Mỗi cạnh gặp cạnh đứng trước nó và cạnh đứng sau nó tại một đỉnh. Cách tô 2 màu lấy từ thuật toán lấy mẫu lại (hạt giống 1) sau 1 lần lấy mẫu lại, và không cạnh nào đơn sắc.
:::

Phương pháp mômen bậc nhất của Chương 1 cần số trung bình các biến cố xấu nhỏ hơn 1. Bổ đề địa phương thay vào đó đòi hỏi mỗi biến cố xấu là hiếm so với số biến cố xấu ở gần nó. Khi đó, với một xác suất dương, có thể nhỏ theo hàm mũ, không biến cố xấu nào xảy ra. P. Erdős và L. Lovász chứng minh bổ đề này năm 1975 để tô màu các siêu đồ thị [@erdoslovasz1975]. Năm 2010, R. A. Moser và G. Tardos chỉ ra rằng một phép tìm kiếm ngẫu nhiên đơn giản tìm ra điểm tốt một cách nhanh chóng [@mosertardos2010].

## Mục tiêu

Sau chương này, bạn có thể:

- tìm một đồ thị phụ thuộc của các biến cố từ các biến mà các biến cố phụ thuộc vào;
- chứng minh bổ đề địa phương dạng tổng quát và dạng đối xứng;
- tô màu các siêu đồ thị và thỏa mãn các công thức $k$-SAT trong đó mỗi cạnh hay mỗi mệnh đề tuyển chỉ gặp ít cạnh hay mệnh đề tuyển khác;
- cải thiện các cận dưới cho $R(k, k)$, cho $R(3, k)$ và cho các số van der Waerden;
- tìm các cách tô màu theo danh sách của đồ thị và các chu trình chẵn trong đồ thị có hướng;
- chạy thuật toán lấy mẫu lại và chặn số bước trung bình của nó.

## Kiến thức cần có

Từ P1, bạn cần [[conditional-probability|xác suất có điều kiện]] (@def:conditional-probability), [[mutually-independent|tính độc lập toàn phần]] (@def:mutually-independent), @prop:cp-independent-complements, @prop:cp-multiplication-rule và cận hợp (@thm:union-bound). Từ D1, bạn cần [[ramsey-number|các số Ramsey]] (@def:ramsey-number) và @thm:van-der-waerden. Từ D3, bạn cần [[list-coloring|tô màu theo danh sách]] (@def:lcol-list-assignment, @def:lcol-choosable) và [[directed-graph|đồ thị có hướng]] (@def:kcon-directed-graph). Từ Chương 1, bạn cần [[uniform-hypergraph|siêu đồ thị đều]] (@def:fmm-hypergraph), [[property-b|tính chất B]] (@def:fmm-property-b), @thm:fmm-property-b-lower và @eq:fmm-ramsey-mean. Từ Chương 2, bạn cần @thm:altr-ramsey-deletion và @prop:altr-r3k.
