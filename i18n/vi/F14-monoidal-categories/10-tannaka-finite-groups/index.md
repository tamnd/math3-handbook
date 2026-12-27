---
title: "Phép dựng lại Tannaka cho nhóm hữu hạn"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/index.md
source_hash: "69c133fc"
translator: agent
reviewed_by: ""
---

Một người có một nhóm hữu hạn và không cho bạn xem nhóm ấy. Bạn chỉ nhận được các biểu diễn của nhóm: các không gian vectơ, các ánh xạ tuyến tính giữa chúng giao hoán với nhóm, và các tích tensor. Các ma trận của những phần tử của nhóm không có trong danh sách. Bạn có tìm được nhóm không?

::: figure fig:tnfg-family {fig=f14-tnfg-family width=0.95}
Một phần tử tác động lên tất cả các biểu diễn cùng một lúc. Ở đây một phép quay $c$ và một phép phản xạ $t$ của tam giác tác động lên biểu diễn tầm thường $K$, lên biểu diễn dấu $L$ và lên mặt phẳng $V$ của $S_3$.
:::

Một phần tử $g$ của nhóm tác động lên mỗi biểu diễn $V$ bởi một ánh xạ tuyến tính $\theta_V$. Các ánh xạ này giao hoán với mọi ánh xạ giữa các biểu diễn, ánh xạ trên $V \otimes W$ là $\theta_V \otimes \theta_W$, và ánh xạ trên biểu diễn tầm thường $K$ là ánh xạ đồng nhất. Có phải mỗi họ $\theta$ với ba tính chất này đều đến từ một phần tử của nhóm không?

Với một nhóm hữu hạn, câu trả lời là “có”, trên mỗi trường, và chứng minh thì ngắn. Đây là trường hợp đầu tiên của *phép dựng lại Tannaka*. Sau đó ta hỏi những phạm trù nào là phạm trù các biểu diễn của một nhóm hay của một đại số Hopf, và điều gì xảy ra nếu các không gian đứng sau các biểu diễn không được cho trước.

## Mục tiêu

Sau chương này bạn có thể:

- tính tất cả các họ tự nhiên $\theta_V \colon V \to V$ từ biểu diễn chính quy;
- chứng minh rằng các họ tương thích với $\otimes$ là các phần tử của nhóm;
- chuyển qua lại giữa các đồng cấu nhóm và các hàm tử giữa các phạm trù biểu diễn, và tìm các nhóm con chuẩn tắc trong phạm trù;
- nhận ra các phạm trù môđun của các đại số Hopf hữu hạn chiều;
- dùng đại số các hàm để xác định hai hàm tử thớ có đẳng cấu hay không, và đưa ra một ví dụ trong đó chúng không đẳng cấu.

## Kiến thức cần có

Từ tập sách này bạn cần các hàm tử monoidal và các phép biến đổi giữa chúng (@def:mnct-monoidal-transformation), đại số Hopf và phần tử kiểu nhóm (@def:hpfm-grouplike), đối ngẫu (@def:rgpv-dual), vật sinh xạ ảnh (@lem:rgpv-generator) và môđun trên đại số Hopf (@thm:rphf-bialgebra). Từ A8 bạn cần môđun trên đại số nhóm (@thm:rgal-modules) và biểu diễn chính quy (@def:rgal-regular). Mục cuối dành cho bạn đọc đã biết G12.
