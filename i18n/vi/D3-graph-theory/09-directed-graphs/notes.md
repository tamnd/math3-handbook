---
title: "Ghi chú"
source: content/D3-graph-theory/09-directed-graphs/notes.md
source_hash: "9d001dc4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1962, A. B. Kahn đưa ra phép sắp xếp tô pô theo các nguồn [@kahn1962], và năm 1972 R. E. Tarjan tìm ra các thành phần liên thông mạnh bằng một lần tìm kiếm theo chiều sâu [@tarjan1972]. H. E. Robbins chứng minh định lý định hướng của ông năm 1939, cho một câu hỏi về đường phố một chiều [@robbins1939]. Năm 1934, L. Rédei chứng minh rằng mọi giải đấu có một đường đi Hamilton, và số các đường đi như vậy là lẻ [@redei1934]. P. Camion chứng minh định lý về chu trình Hamilton năm 1959 [@camion1959], và J. W. Moon làm cho nó thành toàn chu trình theo đỉnh năm 1966 [@moon1966]. Năm 1953, H. G. Landau tìm ra định lý về vua và định lý về điểm, trong một nghiên cứu về thứ bậc mổ nhau ở gà [@landau1953].

B. Roy và T. Gallai chứng minh định lý về đường đi dài nhất một cách độc lập [@roy1967; @gallai1968]. M. Hasse và L. M. Vitaver tìm ra nó vào khoảng cùng thời gian, nên nó thường mang bốn tên. R. P. Stanley đếm các định hướng không chu trình năm 1973 [@stanley1973]. N. G. de Bruijn đếm các dãy de Bruijn nhị phân năm 1946 [@debruijn1946]. Về sau người ta phát hiện rằng C. Flye Sainte-Marie đã tìm ra số đếm này năm 1894. J. von Neumann và O. Morgenstern dùng nhân làm lời giải của trò chơi, M. Richardson chứng minh định lý về nhân của ông năm 1953 [@richardson1953], và V. Chvátal và L. Lovász chứng minh định lý về nửa nhân năm 1974 [@chvatal1974].

## Đi tiếp từ đây

Chương 10 đếm các chu trình Euler của một đồ thị có hướng bằng định lý BEST, và nhờ đó đếm các dãy de Bruijn cho mọi bảng chữ cái. D11, Chương 9 dùng giải đấu, vua và dãy điểm trong các bài toán olympic. D12 Thuật toán nghiên cứu tìm kiếm theo chiều sâu, sắp xếp tô pô và các thành phần liên thông mạnh cùng thời gian chạy của chúng. D13 nghiên cứu các thứ tự bộ phận mà quan hệ tới được của một đồ thị có hướng không chu trình xác định. F4, Chương 10 dùng đồ thị có hướng không chu trình cho các quan hệ phụ thuộc giữa các chứng minh.

## Sách khác

[@bangjensen2009] là một cuốn sách lớn về đồ thị có hướng, với các chương về giải đấu, đồ thị không chu trình và định hướng mạnh. [@west2001, Section 1.4] trình bày đồ thị có hướng, đồ thị de Bruijn và vua. [@cormen2022, Chapter 20] đưa ra sắp xếp tô pô và các thành phần liên thông mạnh dưới dạng thuật toán, cùng chứng minh thời gian chạy của chúng.
