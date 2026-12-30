---
title: "Đa thức Tutte và các bất biến xóa-co"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/index.md
source_hash: "4c321678"
translator: agent
reviewed_by: ""
---

Nhiều số của một đồ thị tuân theo cùng một luật: số của $G$ đến từ các số của $G \setminus e$ và $G / e$. Các cây khung tuân theo luật đó, các cách tô màu đúng tuân theo nó, và các định hướng không chu trình cùng các luồng cũng vậy. Chương này tìm một đa thức hai biến, đa thức Tutte $T(M; x, y)$ của một matroid $M$, chứa cùng lúc mọi số đó. Mỗi bất biến có một luật xóa và co là một giá trị của $T$. Đa thức này có ba bộ mặt: một tổng theo mọi tập con, một công thức truy hồi, và một tổng theo các cơ sở cùng với độ hoạt động (activity) của chúng. Ta dùng mỗi bộ mặt ở chỗ nó cho chứng minh ngắn nhất, và ta kết thúc với các luồng của đồ thị và các trọng số của mã tuyến tính.

::: figure fig:ttp-grid {fig=d13-ttp-grid width=0.6}
Các hệ số của $T(K_4; x, y) = x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$ trong một lưới. Số trong ô ở cột $i$ và hàng $j$ là hệ số của $x^i y^j$; một ô trống là $0$. Theo @sec:ttp-activities, số đó đếm các cây khung của $K_4$ có $i$ cạnh hoạt động trong (internally active) và $j$ cạnh hoạt động ngoài (externally active).
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính đa thức Tutte của một matroid nhỏ bằng tổng theo các tập con và bằng phép xóa và phép co, và dùng nó cho matroid đối ngẫu và tổng trực tiếp;
- đọc ra từ $T$ số cơ sở, số tập độc lập và số tập sinh, đa thức đặc trưng, đa thức sắc độ và số định hướng không chu trình của một đồ thị;
- chứng minh rằng mọi bất biến có một luật xóa và co đều là một giá trị của $T$, và dùng điều này cho độ tin cậy của một mạng;
- sắp thứ tự các phần tử, tìm độ hoạt động trong và độ hoạt động ngoài của mỗi cơ sở, và chứng minh rằng chúng cho các hệ số của $T$;
- đếm các luồng khác không khắp nơi (nowhere-zero flow) của một đồ thị với giá trị trong một nhóm abel hữu hạn, và liên hệ chúng với các cách tô màu các mặt của một đồ thị phẳng đã vẽ;
- tính đa thức trọng số của một mã tuyến tính từ matroid của nó và chứng minh đồng nhất thức MacWilliams.

## Kiến thức cần có

Từ Chương 8, bạn cần cơ sở, hạng và bao đóng (@prop:mtd-bases, @thm:mtd-rank, @def:mtd-closure, @thm:mtd-closure, @prop:mtd-flats), mạch và phần tử khuyên (@def:mtd-circuit, @def:mtd-loop), [[fundamental-circuit|mạch cơ bản]] (@prop:mtd-fundamental) và [[uniform-matroid|matroid đều]] (@def:mtd-uniform). Từ Chương 9, bạn cần đa thức đặc trưng và tổng của nó theo các tập con (@def:glt-characteristic, @prop:glt-subsets, @prop:glt-chromatic). Từ Chương 10, bạn cần matroid đối ngẫu, đối mạch và phần tử đối khuyên (@thm:mdm-dual, @def:mdm-cocircuit, @prop:mdm-cocircuits), minor (@def:mdm-minor, @prop:mdm-minors), đối mạch cơ bản (@lem:mdm-fundamental-pair), đồ thị đối ngẫu của một đồ thị phẳng đã vẽ (@prop:mdm-plane-dual), ma trận của matroid đối ngẫu (@prop:mdm-representable-dual) và [[direct-sum-of-matroids|tổng trực tiếp]] (@def:mdm-direct-sum). Từ D1, bạn cần [[multigraph|đa đồ thị]], [[bridge|cầu]], [[spanning-tree|cây khung]] và nguyên lý [[inclusion-exclusion|bao hàm và loại trừ]] (@thm:inclusion-exclusion). Từ D3, bạn cần [[chromatic-polynomial|đa thức sắc độ]] (@thm:vcol-deletion-contraction), định lý Stanley về các định hướng không chu trình (@thm:vcol-stanley) và [[plane-dual-graph|đồ thị đối ngẫu]] (@def:kur-dual). Nhóm abel, vành giao hoán và trường hữu hạn chỉ xuất hiện qua định nghĩa của chúng. Nơi định nghĩa của chúng lần lượt là A3, A4 và A5.
