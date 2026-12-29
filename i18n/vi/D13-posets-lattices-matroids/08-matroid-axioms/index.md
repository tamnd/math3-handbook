---
title: "Matroid: tính độc lập, hạng, mạch và bao đóng"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/index.md
source_hash: "e8a2dc30"
translator: agent
reviewed_by: ""
---

Có những tập vectơ độc lập tuyến tính, và có những tập cạnh của một đồ thị không chứa chu trình nào. Hai loại tập này tuân theo cùng một vài luật. Một *matroid* là một tập hữu hạn cùng với một họ các tập con tuân theo các luật đó, và không có gì thêm. Chương này nêu các luật dưới năm dạng: theo các tập độc lập, theo hạng, theo mạch, theo bao đóng và theo thuật toán tham lam. Chương này chứng minh rằng năm dạng đó mô tả cùng những đối tượng. @fig:mtd-two-lists cho thấy năm vectơ và năm cạnh có cùng các tập độc lập.

::: figure fig:mtd-two-lists {fig=d13-mtd-two-lists width=0.8}
Bên trái: năm vectơ $a = (1,0,0)$, $b = (0,1,0)$, $c = (1,1,0)$, $d = (0,0,1)$ và $e = (1,1,1)$ của $\mathbb{Q}^3$, vẽ từ gốc tọa độ. Bên phải: một đồ thị có bốn đỉnh và năm cạnh mang cùng các tên đó. Một tập vectơ độc lập tuyến tính khi và chỉ khi các cạnh cùng tên không chứa chu trình nào. Các hệ thức $a + b = c$ và $c + d = e$ ứng với các tam giác $abc$ và $cde$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra các luật của matroid cho các vectơ, cho các cạnh của một đồ thị, cho các công việc có hạn chót và cho các tập mà một cặp ghép phủ;
- đi từ các tập độc lập của một matroid đến các cơ sở, hàm hạng, các mạch, bao đóng và các phẳng của nó, rồi đi ngược lại, và chứng minh rằng mỗi mô tả đó có một danh sách luật ngắn của riêng nó;
- chứng minh rằng thuật toán tham lam tìm được một cơ sở có trọng số lớn nhất với mọi trọng số khi và chỉ khi họ đã cho là một matroid, và dùng thuật toán đó cho các cây khung, các công việc và các công nhân;
- tính các mạch, các phẳng và các siêu phẳng của một matroid nhỏ, chẳng hạn matroid của đồ thị đầy đủ $K_4$;
- vẽ một matroid hạng 3 bằng các điểm và các đường, và mô tả các matroid đều, matroid Fano, matroid không Fano và matroid của Vámos.

## Kiến thức cần có

Bạn cần [[linear-independence|tính độc lập tuyến tính]], [[span|bao tuyến tính]], [[basis|cơ sở]] và bổ đề trao đổi (@thm:exchange, @def:basis) từ A1, trên một [[field|trường]] bất kỳ. Từ D1, bạn cần [[multigraph|đa đồ thị]], [[graph-cycle|chu trình]], [[forest|rừng]], [[spanning-tree|cây khung]] (@def:forest, @def:spanning-tree, @prop:tree-forest-edges) và thuật toán Kruskal (@alg:kruskal). @sec:mtd-transversals dùng [[bipartite-graph|đồ thị hai phía]], [[matching|cặp ghép]] và [[augmenting-path|đường tăng]] (@def:augmenting-path, @thm:berge). @sec:mtd-closure dùng các toán tử bao đóng của @sec:dml-closure. Nơi định nghĩa từ matroid là Mục 7.5 của D12, và Chương 8 của C7 dùng hàm hạng và các mạch cho bài toán tối ưu. Chương này không dùng các cuốn sách đó: nó định nghĩa lại từng từ và chứng minh mọi điều mà nó dùng.
