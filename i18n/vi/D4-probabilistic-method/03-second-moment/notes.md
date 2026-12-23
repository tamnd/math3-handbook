---
title: Ghi chú
source: content/D4-probabilistic-method/03-second-moment/notes.md
source_hash: "5c540ff1"
translator: agent
reviewed_by: ""
---

## Lịch sử

G. H. Hardy và S. Ramanujan chứng minh năm 1917 rằng hầu hết mọi số nguyên $n$ có khoảng $\ln \ln n$ ước nguyên tố [@hardyramanujan1917]. Chứng minh của họ đếm các số nguyên có một số ước nguyên tố cho trước. P. Turán tìm ra chứng minh của @sec:smm-hardy-ramanujan năm 1934 [@turan1934]. Ông chặn tổng các bình phương $(\omega(n) - \ln \ln N)^2$. Tổng của $1/p$ mà chứng minh cần có từ F. Mertens năm 1874 [@mertens1874]. P. Erdős và M. Kac chứng minh phân phối chuẩn của @prop:smm-erdos-kac năm 1940 [@erdoskac1940].

R. E. A. C. Paley và A. Zygmund chứng minh bất đẳng thức của họ năm 1932 cho các chuỗi hàm ngẫu nhiên [@paleyzygmund1932]. Cận cho các tổng tập con phân biệt của @sec:smm-subset-sums thuộc về P. Erdős và L. Moser năm 1955, và Erdős đã hỏi liệu có thể bỏ thừa số $\sqrt{k}$ hay không. J. H. Conway và R. K. Guy tìm ra các tập của @sec:smm-subset-sums năm 1968. Chứng minh của ta bằng bất đẳng thức Chebyshev theo [@alon2016, Chapter 4].

P. Erdős và A. Rényi tìm ra các ngưỡng cho các bản sao của $K_4$ và của các đồ thị cân bằng khác năm 1960 [@erdosrenyi1960]. B. Bollobás tìm ra ngưỡng của mọi đồ thị cố định năm 1981, với phần dày nhất của đồ thị như trong @sec:smm-limits. D. W. Matula nhận thấy vào đầu những năm 1970 rằng số clique của $G(n, 1/2)$ chỉ nhận ít giá trị. G. R. Grimmett và C. J. H. McDiarmid chứng minh năm 1975 rằng nó xấp xỉ $2 \log_2 n$, và B. Bollobás và P. Erdős chứng minh sự tập trung tại hai điểm năm 1976 [@bollobaserdos1976].

## Đi tiếp từ đây

Chương 4 tìm ngưỡng của mọi đồ thị cố định $H$ trong $G(n, p)$ từ phần dày nhất của $H$ (@sec:smm-limits) và phương pháp mômen bậc hai. Chương 9 chứng minh bất đẳng thức Janson và các giới hạn Poisson. Chúng cho các cận nhỏ theo hàm mũ cho $\mathbb{P}(X = 0)$ mà mômen bậc hai không cho được, như trong @exr:smm-binomial-zero. P1 trình bày đầy đủ phương sai, bất đẳng thức Chebyshev và định lý giới hạn trung tâm.

## Sách khác

[@alon2016, Chapter 4] trình bày phương pháp mômen bậc hai với số ước nguyên tố, các tổng tập con phân biệt, các ngưỡng và số clique. [@jansonluczakrucinski2000, Chapter 3] trình bày ngưỡng của các đồ thị con nhỏ, cùng với các đồ thị không cân bằng. [@hardy2008, Chapter 22] trình bày bậc chuẩn của $\omega(n)$ và $\Omega(n)$ và định lý Mertens.
