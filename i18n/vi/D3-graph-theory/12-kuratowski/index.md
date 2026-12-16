---
title: "Định lý Kuratowski"
source: content/D3-graph-theory/12-kuratowski/index.md
source_hash: "3232665d"
translator: agent
reviewed_by: ""
---

Một số đồ thị vẽ được trong mặt phẳng mà không có giao điểm, và một số thì không. Một hình vẽ có giao điểm không giải quyết được câu hỏi, vì có thể có một hình vẽ tốt hơn. @fig:kur-opening cho thấy khối lập phương được vẽ hai lần, lần đầu có giao điểm và lần sau không có. Với $K_{3,3}$ mọi hình vẽ đều có một giao điểm, và D1 đã chứng minh điều này bằng công thức Euler.

::: figure fig:kur-opening {fig=d3-kur-opening width=1.0}
(a) Khối lập phương $Q_3$ vẽ như một cái hộp nhìn theo phối cảnh: hai cạnh của nó cắt hai cạnh khác. (b) Cùng đồ thị đó vẽ như một hình vuông bên trong một hình vuông, không có giao điểm. (c) Đồ thị $K_{3,3}$, với một giao điểm được khoanh tròn. Không hình vẽ nào của $K_{3,3}$ tránh được mọi giao điểm.
:::

Năm 1930 K. Kuratowski tìm ra câu trả lời đầy đủ [@kuratowski1930]. Một đồ thị vẽ được mà không có giao điểm đúng khi nó không chứa phép chia nhỏ nào của $K_5$ và không chứa phép chia nhỏ nào của $K_{3,3}$. D1 đã phát biểu định lý này mà không chứng minh. Chương này chứng minh nó, và dùng chứng minh đó cho nhiều việc hơn: một hình vẽ với các cạnh thẳng và các mặt lồi, một phép kiểm tra tính phẳng là một thuật toán, và các cách tô màu bản đồ.

Định lý bốn màu nói rằng mọi đồ thị phẳng đều có một cách tô bằng bốn màu. Các chứng minh của nó dùng máy tính, và năm 2005 G. Gonthier kiểm tra một chứng minh đầy đủ bằng một trợ lý chứng minh [@gonthier2008]. Chương này kết thúc với chứng minh hình thức đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- làm việc với đồ thị đối ngẫu của một đồ thị phẳng đã vẽ và với các tam giác phân phẳng;
- tìm các phép chia nhỏ và các minor của $K_5$ và $K_{3,3}$ trong một đồ thị, và đổi loại này thành loại kia;
- chứng minh định lý Kuratowski và dạng của nó do Wagner đưa ra;
- vẽ một đồ thị phẳng 3-liên thông với các cạnh thẳng và các mặt lồi bằng phương pháp của Tutte;
- kiểm tra một đồ thị có phẳng hay không, và đưa ra một hình vẽ hoặc một phép chia nhỏ của $K_5$ hay $K_{3,3}$ làm câu trả lời;
- giải thích phương pháp phóng điện của định lý bốn màu;
- tìm các mặt và giống của một hệ quay, và chứng minh cận Heawood cho các cách tô màu trên mặt cong.

## Kiến thức cần có

Từ D1 bạn cần [[plane-graph|đồ thị phẳng đã vẽ]] và [[planar-graph|đồ thị phẳng]] (@def:plane-graph), [[face-of-plane-graph|mặt]] (@def:face) và định lý đường cong Jordan cho đa giác (@thm:col-jordan). Bạn cũng cần công thức Euler (@thm:euler-formula), cận cho số cạnh (@prop:planar-edge-bound) và định lý năm màu cùng với [[kempe-chain|xích Kempe]] (@thm:five-color). Từ tập này bạn cần các đồ thị 3-liên thông (@def:kcon-k-connected), phép co cùng với bổ đề Thomassen (@def:kcon-contraction, @thm:kcon-contractible-edge), phân tích tai (@def:kcon-ear-decomposition), đồ thị tới hạn (@thm:vcol-critical-degree) và định lý Tait (@thm:ecol-tait). Mục 4 dùng dạng toàn phương Laplace @eq:gmx-laplacian-form.

Mọi đồ thị đều hữu hạn và đơn trừ khi ta nói khác. Các đồ thị $K_5$ và $K_{3,3}$ là các [đồ thị Kuratowski]{.idx}.
