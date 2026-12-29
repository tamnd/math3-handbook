---
title: "Topos sơ cấp và bộ phân loại vật con"
source: content/F10-topos-theory/05-elementary-toposes/index.md
source_hash: "2e178edc"
translator: agent
reviewed_by: ""
---

Chương 1 đến 4 đã dựng các topos từ các site. Chương này đòi hỏi ít hơn: các giới hạn hữu hạn và một vật tập lũy thừa cho mỗi vật. Các tiên đề này của Lawvere và Tierney đúng cho các tập hữu hạn, dù phạm trù các tập hữu hạn không phải là topos Grothendieck, và đúng cho mỗi topos Grothendieck. Mọi cách dựng khác suy ra từ chúng, theo thứ tự của @fig:etop-opening.

::: figure fig:etop-opening {fig=f10-etop-opening width=0.95}
Một topos được làm từ những gì. Hai ô ở trên cùng là các tiên đề: các giới hạn hữu hạn và các vật tập lũy thừa. Một mũi tên đi từ một cách dựng đến một cách dựng được làm từ nó, và mũi tên ghi mục có chứng minh. Bộ phân loại vật con là vật tập lũy thừa của $1$. Các vật lũy thừa là các phần của các vật tập lũy thừa. Các đối giới hạn đến từ hàm tử vật tập lũy thừa theo định lý Paré, và các ảnh cùng đại số Heyting $\Omega$ đến sau chúng. Các phạm trù lát cắt và phép đệ quy trên các số tự nhiên dùng các vật lũy thừa. Chương trình kiểm tra rằng đồ thị của các mũi tên không có chu trình và rằng mỗi ô đến được từ các tiên đề.
:::

Mục 5.2 phát biểu các tiên đề và kiểm tra ba họ ví dụ. Mục 5.3 dựng các vật lũy thừa bên trong các vật tập lũy thừa. Mục 5.4 là bước khó nhất: hàm tử vật tập lũy thừa có tính đơn tử, nên các đối giới hạn trong một topos đến từ các giới hạn trong phạm trù đối của nó. Mục 5.5 chứng minh rằng các phạm trù lát cắt là các topos, và Mục 5.6 chứng minh các điều kiện về tính khớp của Chương 4. Mục 5.7 biến $\Omega$ thành một đại số Heyting, Mục 5.8 thêm các số tự nhiên, và Mục 5.9 phát biểu các tiên đề của Lawvere cho phạm trù các tập hợp.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu các tiên đề của một topos sơ cấp và kiểm tra chúng cho các tập hữu hạn, các đồ thị hữu hạn, các $G$-tập hữu hạn và các topos Grothendieck;
- dựng các vật lũy thừa và các đối giới hạn hữu hạn từ các vật tập lũy thừa;
- chứng minh rằng mỗi phạm trù lát cắt của một topos là một topos, và rằng phép kéo lùi có liên hợp ở cả hai phía;
- phân tích một ánh xạ thành một toàn cấu theo sau là một đơn cấu, và chứng minh rằng một topos là một tiền topos;
- tính các phép toán của $\Omega$, và kiểm tra xem một topos có là topos Boole không;
- dùng một vật số tự nhiên cho phép đệ quy có tham số;
- kiểm tra từng tiên đề một của lý thuyết sơ cấp của phạm trù các tập hợp.

## Kiến thức cần có

Từ Chương 1 bạn cần các bộ phân loại vật con (@def:pshf-classifier), các vật tập lũy thừa của các tiền bó (@prop:pshf-power), các đại số Heyting (@def:pshf-heyting-algebra) và các phần tử toàn cục (@prop:pshf-global). Từ Chương 3 bạn cần các giới hạn, các vật lũy thừa, phép bó hóa và bộ phân loại của các bó (@prop:shfs-limits-colimits, @prop:shfs-exponential, @thm:shfs-sheafification, @thm:shfs-classifier). Từ Chương 4 bạn cần các tổng rời, các quan hệ tương đương và các tiền topos (@def:gira-disjoint, @def:gira-equivalence-relation, @def:gira-pretopos). Từ F6 bạn cần các vật con (@def:aft-subobject), các tích thớ (@prop:lim-pasting), các phạm trù đóng Descartes (@def:mcc-cartesian-closed) và các đơn tử cùng định lý Beck (@def:mnd-eilenberg-moore, @thm:mnd-beck). Từ F3 bạn cần các bản số giới hạn mạnh (@def:cof-strong-limit) và các số beth (@def:crd-beth).
