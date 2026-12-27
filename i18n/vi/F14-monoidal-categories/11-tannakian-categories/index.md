---
title: "Phạm trù Tannaka và phép dựng lại các lược đồ nhóm afin"
source: content/F14-monoidal-categories/11-tannakian-categories/index.md
source_hash: "b74056fd"
translator: agent
reviewed_by: ""
---

Ta có thể tìm lại một nhóm hữu hạn từ các biểu diễn của nó và các tích tensor của chúng. Nhiều phạm trù trông giống như phạm trù các biểu diễn của một nhóm mà không đến từ một nhóm hữu hạn nào: các không gian phân bậc, các không gian với một ánh xạ lũy linh, các biểu diễn của $\operatorname{SL}_2$. Có phải đằng sau các phạm trù ấy luôn có một nhóm không, và đó là loại nhóm nào?

::: figure fig:tnag-functor {fig=f14-tnag-functor width=0.95}
Nhóm $\operatorname{SL}_2$ là một quy tắc cho ta một nhóm ứng với mỗi đại số. Ở đây ta lấy giá trị của quy tắc này tại ba đại số trên trường $\mathbb{F}_2$: tại $\mathbb{F}_2$, tại trường $\mathbb{F}_4$, và tại $\mathbb{F}_2[e]$ với $e^2 = 0$. Mỗi đồng cấu đại số cho ta một đồng cấu nhóm.
:::

Câu trả lời là “có” đối với một lớp phạm trù rộng. Khi đó nhóm không chỉ được cho bởi một tập hợp các phần tử. Nhóm là một quy tắc cho ta một nhóm ứng với mỗi đại số giao hoán, như trong @fig:tnag-functor. Quy tắc ấy được lưu trữ trong một đại số Hopf giao hoán, đó là đại số các hàm trên nhóm.

Định lý chính nói như sau. Hãy lấy một phạm trù abel có tích tensor, phép đối xứng và các vật đối ngẫu, cùng với một hàm tử đến các không gian hữu hạn chiều tương thích với tất cả các cấu trúc này. Khi đó phạm trù ấy là phạm trù các biểu diễn của một nhóm thuộc loại này, và nhóm ấy là nhóm các đối xứng của hàm tử.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển từ một lược đồ nhóm afin sang đại số Hopf của lược đồ ấy và ngược lại;
- viết một biểu diễn dưới dạng một đối môđun, và xác định biểu diễn ấy có trung thành hay không;
- tính đối đại số của một phạm trù có một hàm tử khớp và trung thành đến các không gian;
- chứng minh định lý chính, và nói được giả thiết nào cho ta phần nào của nhóm;
- đưa ra một phạm trù trên $\mathbb{R}$ có một hàm tử thớ trên $\mathbb{C}$ và không có hàm tử thớ nào trên $\mathbb{R}$.

## Kiến thức cần có

Từ tập sách này bạn cần đối đại số và đại số Hopf (@def:hpfm-hopf-algebra, @thm:hpfm-antipode), vật đối ngẫu và phạm trù cứng (@thm:rgpv-transformation-iso, @lem:rgpv-generator), và đối môđun (@def:rphf-comodule, @thm:rphf-finiteness). Chương 10 xét trường hợp nhóm hữu hạn, và không chứng minh nào ở đây dùng đến chương đó. Từ F6 bạn cần bổ đề Yoneda (@thm:yon-lemma) và phạm trù abel, và từ A2 bạn cần phân tích Jordan-Chevalley (@thm:minp-jordan-chevalley). Ta không dùng hình học đại số.
