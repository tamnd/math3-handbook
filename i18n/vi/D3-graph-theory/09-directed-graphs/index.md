---
title: "Đồ thị có hướng và giải đấu"
source: content/D3-graph-theory/09-directed-graphs/index.md
source_hash: "0e9e88f0"
translator: agent
reviewed_by: ""
---

Năm đội đấu vòng tròn: mỗi cặp đội gặp nhau một lần, và một trong hai đội thắng. Vẽ một mũi tên từ đội thắng tới đội thua, ta được một giải đấu, như trong @fig:dig-opening. Đội nào giỏi nhất? Đội thắng nhiều nhất không nhất thiết thắng mọi đội. Nhưng nó thắng trực tiếp mỗi đội khác, hoặc thắng một đội đã thắng đội đó. Một đội như vậy là một vua, và mọi giải đấu đều có một vua.

::: figure fig:dig-opening {fig=d3-dig-opening width=0.42}
Một giải đấu vòng tròn của năm đội. Một mũi tên đi từ đội thắng tới đội thua. Đội $a$ thắng ba trận và là một vua: nó tới được mỗi đội khác theo nhiều nhất hai mũi tên. Đội $e$ chỉ thắng một trận.
:::

Chương 1 đã định nghĩa đồ thị có hướng và dùng chúng để tìm các đường đi rời nhau. Chương này nghiên cứu chính chúng. Một đồ thị có hướng không có chu trình có hướng có một thứ tự tuyến tính trong đó mọi cung đều đi về phía trước. Một đồ thị có hướng tổng quát tách thành các thành phần liên thông mạnh, và các thành phần này tạo thành một đồ thị có hướng không có chu trình có hướng. Các giải đấu có đường đi Hamilton, và trong một giải đấu liên thông mạnh có $n$ đỉnh, mỗi đỉnh nằm trên các chu trình có hướng với mọi độ dài từ 3 đến $n$. Landau đã tìm ra những dãy số trận thắng nào có thể xảy ra. Các đường đi có hướng dài nhất trên mọi định hướng của một đồ thị cho sắc số của nó. Định lý Euler cho đồ thị có hướng dựng nên các dãy de Bruijn, và một phép quy nạp tìm ra một tập đỉnh gần với mọi đỉnh khác trong mọi đồ thị có hướng.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một thứ tự tôpô của một đồ thị có hướng không có chu trình có hướng, và tìm các thành phần liên thông mạnh của một đồ thị có hướng bất kỳ bằng thuật toán Tarjan;
- chứng minh định lý Robbins về các định hướng mạnh;
- chứng minh rằng mọi giải đấu có một đường đi Hamilton, và trong một giải đấu liên thông mạnh có $n$ đỉnh, qua mỗi đỉnh có một chu trình với mỗi độ dài từ 3 đến $n$;
- chứng minh các định lý Landau về vua và về dãy điểm, và kiểm tra một dãy;
- chứng minh định lý Gallai-Roy và phép đếm của Stanley cho các định hướng không chu trình;
- dựng các dãy de Bruijn từ các chu trình Euler;
- tìm nhân của một đồ thị có hướng không có chu trình có hướng, và một nửa nhân của một đồ thị có hướng bất kỳ.

## Kiến thức cần có

Từ D1 bạn cần [[walk|các hành trình]], [[graph-path|các đường đi]] và [[graph-cycle|các chu trình]], [[depth-first-search|tìm kiếm theo chiều sâu]] (@alg:dfs), [[bridge|các cầu]], [[eulerian-circuit|các chu trình Euler]] cùng định lý Euler (@thm:euler-trail), định lý Hall (@thm:hall), [[chromatic-number|sắc số]] (@def:chromatic-number) và [[word|các từ]] trên một bảng chữ cái. Từ Chương 1 bạn cần [[directed-graph|các đồ thị có hướng]] cùng các bậc của chúng (@def:kcon-directed-graph, @eq:kcon-directed-handshake) và các phép phân tích tai đóng (@thm:kcon-closed-ears). Từ Chương 5 bạn cần đa thức sắc số và định lý Stanley (@thm:vcol-stanley). Từ Chương 7 bạn cần [[graph-orientation|các định hướng]] (@def:lcol-orientation) và [[digraph-kernel|các nhân]] (@def:lcol-kernel).
