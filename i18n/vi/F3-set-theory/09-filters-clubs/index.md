---
title: Bộ lọc, siêu lọc, tập club và bổ đề Fodor
source: content/F3-set-theory/09-filters-clubs/index.md
source_hash: "da05dc90"
translator: agent
reviewed_by: ""
---

Cho $f$ gửi mỗi số thứ tự giới hạn đếm được khác không $\alpha$ tới một số thứ tự $f(\alpha) < \alpha$. Mỗi giá trị nhỏ hơn đối số của nó, nên $f$ đẩy các số thứ tự giới hạn xuống. Bổ đề Fodor nói rằng $f$ không thể trải chúng ra: có một giá trị $\gamma$ duy nhất được nhận trên một tập lớn theo một nghĩa chính xác. @fig:club-opening cho thấy hình ảnh này. Chương này làm chính xác cụm từ “tập lớn”, và chứng minh bổ đề Fodor.

::: figure fig:club-opening {fig=f3-club-opening width=0.9}
Một hàm lùi trên các số thứ tự giới hạn. Phía trên mỗi số thứ tự giới hạn $\alpha$, một mũi tên đi xuống từ đường chéo tới độ cao $f(\alpha) < \alpha$. Bổ đề Fodor nói rằng có một giá trị $\gamma$, ở đây được tô màu, có một tập dừng các đối số.
:::

Một họ các tập lớn là một bộ lọc. Ba mục đầu nghiên cứu các bộ lọc trên một tập bất kỳ: các bộ lọc chính, các tập có phần bù hữu hạn, và các siêu lọc, vốn quyết định với mỗi tập xem nó có lớn hay không. Siêu lọc tồn tại nhờ bổ đề Zorn. Chúng cho giới hạn của các dãy bị chặn và một chứng minh ngắn của định lý Ramsey cho các cặp. Các mục cuối làm việc trên một bản số chính quy không đếm được $\kappa$, chẳng hạn $\omega_1$. Ở đó các tập đóng không bị chặn, hay các tập club, sinh ra một bộ lọc. Các tập giao với mỗi tập club là các tập dừng, và bổ đề Fodor là một định lý về chúng. Định lý Ulam khép lại chương: không có siêu lọc nào trên $\omega_1$ vừa không chính vừa đóng với các giao đếm được.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một họ tập có là một bộ lọc, một iđêan hay một siêu lọc hay không, và liệt kê các bộ lọc trên một tập hữu hạn bằng @alg:club-filters và @alg:club-ultrafilters;
- chứng minh rằng mỗi siêu lọc trên một tập hữu hạn là bộ lọc chính, và rằng mỗi bộ lọc mở rộng được thành một siêu lọc;
- lấy giới hạn của một dãy bị chặn theo một siêu lọc, và chứng minh định lý Ramsey cho các cặp bằng một siêu lọc không chính;
- chứng minh rằng ít hơn $\kappa$ tập club trong một $\kappa$ chính quy không đếm được giao nhau thành một tập club, và rằng giao chéo của $\kappa$ tập club là một tập club;
- phân biệt tập dừng với tập club, và chứng minh bổ đề Fodor;
- chứng minh định lý Ulam bằng ma trận Ulam;
- đọc các tên Mathlib `Filter`, `Ultrafilter`, `IsClub`, `IsStationary` và `exists_isStationary_preimage_singleton`.

## Kiến thức cần có

Bạn cần tập hữu hạn và tập đếm được từ F1, Chương 10 (@def:finite-set, @def:countable). Bạn cần số thứ tự, số thứ tự giới hạn và cận trên nhỏ nhất từ Chương 3 (@def:wo-ordinal, @def:wo-limit, @prop:wo-sup), hàm chuẩn tắc từ Chương 4 (@def:tfr-normal, @thm:tfr-fixed-point), và các aleph từ Chương 6 (@def:crd-aleph). Bạn cần bổ đề Zorn và hợp đếm được từ Chương 7 (@thm:cho-zorn, @prop:cho-countable-union), và độ đồng cuối và bản số chính quy từ Chương 8 (@def:cof-cofinality, @def:cof-regular, @thm:cof-successor-regular).
