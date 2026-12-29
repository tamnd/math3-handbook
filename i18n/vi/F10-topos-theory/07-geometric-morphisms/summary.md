---
title: "Tóm tắt"
source: content/F10-topos-theory/07-geometric-morphisms/summary.md
source_hash: "d85dba8b"
translator: agent
reviewed_by: ""
---

- Một cấu xạ hình học $f \colon \mathcal{F} \to \mathcal{E}$ là một phép liên hợp $f^\ast \dashv f_\ast$ có ảnh ngược khớp trái. Các phép biến đổi đi giữa các ảnh ngược (@def:gmor-geometric-morphism). Mỗi topos Grothendieck có một ánh xạ đến $\mathsf{Set}$, duy nhất sai khác một đẳng cấu duy nhất (@prop:gmor-to-sets).
- Các ánh xạ vào $\mathsf{PSh}(\mathcal{C})$ là các hàm tử phẳng $\mathcal{C} \to \mathcal{E}$, qua $f \mapsto f^\ast \mathsf{y}$ và $A \mapsto - \otimes_{\mathcal{C}} A$ (@thm:gmor-diaconescu). Trên một phạm trù có các giới hạn hữu hạn, phẳng nghĩa là khớp trái (@thm:gmor-lex-extension). Trong trường hợp tổng quát, phẳng nghĩa là lọc: ba họ là toàn cấu đồng thời (@thm:gmor-filtering).
- Các ánh xạ vào $\mathsf{Sh}(\mathcal{C}, J)$ là các hàm tử phẳng liên tục (@thm:gmor-continuous). Các cấu xạ site cho các cấu xạ hình học (@prop:gmor-site-morphism), và các ánh xạ khung là các cấu xạ hình học giữa các topos locale (@prop:gmor-frames).
- Một điểm là một ánh xạ đi từ $\mathsf{Set}$. Các điểm của $\mathsf{PSh}(\mathcal{C})$ là các hàm tử có phạm trù các phần tử đối lọc (@prop:gmor-points-presheaf). Các điểm của $\mathsf{Sh}(X)$ là các tập đóng bất khả quy, và chúng là các điểm của $X$ khi và chỉ khi $X$ là sober (@thm:gmor-points-space).
- Một lớp điểm tách các ánh xạ khi và chỉ khi nó nhận biết các sàng phủ (@prop:gmor-enough-points), và khi đó có một tập điểm cũng tách các ánh xạ (@cor:gmor-set-of-points). Các bó trên một đại số Boole đầy đủ không có nguyên tử thì không có điểm nào (@prop:gmor-no-points).
- Một topos có một site mạch lạc thì có một tập điểm tách các ánh xạ (@thm:gmor-deligne).
- Các ánh xạ trên $\mathcal{E}$ vào $\mathcal{E}/X$ là các phần tử toàn cục của $f^\ast X$ (@prop:gmor-slice-maps). Các ánh xạ vào $\mathsf{PSh}(G)$ là các $G$-torsor trái (@thm:gmor-torsors).
- Gói `examples/F10/points` kiểm tra các điều kiện lọc, tìm các điểm của các topos tiền bó nhỏ và tính các hiện thực của các đồ thị.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^\ast \dashv f_\ast$ | ảnh ngược và ảnh trực tiếp của một cấu xạ hình học | @sec:gmor-definition |
| $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$ | các cấu xạ hình học và các phép biến đổi giữa chúng | @sec:gmor-definition |
| $P \otimes_{\mathcal{C}} A$ | tích tensor của một tiền bó và một hàm tử | @sec:gmor-flat |
| $\operatorname{el}(A)$ | phạm trù các phần tử của một hàm tử $A \colon \mathcal{C} \to \mathsf{Set}$ | @sec:gmor-flat |
| $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$ | các hàm tử phẳng và các phép biến đổi giữa chúng | @sec:gmor-flat |
| $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ | các hàm tử phẳng liên tục | @sec:gmor-continuous |
| $\mathsf{Sh}(L)$ | các bó trên một khung với tôpô hợp | @sec:gmor-continuous |
| $\mathsf{Pt}(\mathcal{E})$ | các điểm của một topos | @sec:gmor-points |
| $X_p$ | thớ của $X$ tại một điểm $p$ | @sec:gmor-points |
| $S_p$ | phần của $A_p(c)$ mà một sàng $S$ chạm tới | @sec:gmor-enough-points |
| $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$ | các ánh xạ trên $\mathcal{E}$ vào một topos lát cắt | @sec:gmor-torsors |
| $\mathsf{Tors}_G(\mathcal{E})$ | các $G$-torsor trái trong $\mathcal{E}$ | @sec:gmor-torsors |
