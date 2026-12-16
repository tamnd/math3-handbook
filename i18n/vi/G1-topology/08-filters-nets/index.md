---
title: Bộ lọc và lưới
source: content/G1-topology/08-filters-nets/index.md
source_hash: "fb03eaa5"
translator: agent
reviewed_by: ""
---

Trong một không gian mêtric, dãy tìm ra bao đóng của một tập, kiểm tra tính liên tục và kiểm tra tính compact. Trong một không gian tổng quát, dãy không làm được các việc này. Các Chương 1 và 2 đã gặp đường thẳng đối đếm được, nơi một tập có thể có các điểm trong bao đóng mà không dãy nào của tập đó đi tới được. Chương này thay dãy bằng một họ điểm có chỉ số trong một tập có thứ tự lớn hơn. @fig:fil-opening cho thấy ví dụ chính: lưới có một điểm trong mỗi lân cận của $p$, và các lân cận nhỏ hơn đứng sau trong thứ tự.

::: figure fig:fil-opening {fig=g1-fil-opening width=0.8}
Một lưới hội tụ tới $p$. Các chỉ số của nó là các lân cận của $p$, và một lân cận nhỏ hơn đứng sau. Trong mỗi lân cận $U$, lưới có một điểm $x_U$, được vẽ bên ngoài tập nhỏ hơn tiếp theo. Các điểm của các chỉ số đứng sau nằm trong các tập nhỏ hơn, nên chúng thu dần về $p$.
:::

Có hai cách làm cho ý tưởng này chính xác. Một lưới là một hàm từ một tập định hướng, như trong hình. Một bộ lọc là một họ các tập lớn, như trong F3, Chương 9. Hai cách cho cùng một lý thuyết, và chương này chứng minh điều đó. Lưới trông giống dãy, nên các chứng minh của N3 chuyển sang với ít thay đổi. Bộ lọc là các họ tập, nên chúng không cần tập chỉ số, và Mathlib lấy chúng làm ngôn ngữ cho mọi giới hạn.

Mục cuối dùng siêu lọc. Một không gian compact khi và chỉ khi mỗi siêu lọc trên nó hội tụ. Chương 9 chứng minh định lý Tychonoff bằng tiêu chuẩn này.

## Mục tiêu

Sau chương này bạn có thể:

- đưa ra các không gian mà ở đó dãy không tìm ra được bao đóng, và chứng minh rằng các không gian thỏa tiên đề đếm được thứ nhất là không gian dãy;
- tìm bao đóng, kiểm tra tính liên tục và kiểm tra tính chất Hausdorff bằng lưới và bằng bộ lọc;
- đi từ một lưới tới bộ lọc các phần đuôi của nó và từ một bộ lọc tới lưới của nó, và giải thích tại sao hai đối tượng cho cùng các giới hạn;
- dựng một lưới con hội tụ từ một điểm tụ;
- chứng minh rằng một không gian compact khi và chỉ khi mỗi siêu lọc trên nó hội tụ, và khi và chỉ khi mỗi lưới có một lưới con hội tụ.

## Kiến thức cần có

Từ F3, bạn cần bộ lọc, siêu lọc và sự tồn tại của siêu lọc theo bổ đề Zorn (@def:club-filter, @def:club-ultrafilter, @prop:club-ultrafilter-char, @thm:club-ultrafilter-exists), và sự kiện một tập đếm được các số thứ tự đếm được có một cận trên nhỏ hơn $\omega_1$ (@thm:cof-successor-regular, @lem:cof-bounded). Từ N3, bạn cần dãy trong các không gian mêtric. Từ các Chương 1 và 2, bạn cần lân cận, dãy hội tụ, tôpô thứ tự, tính liên tục tại một điểm và bao đóng qua các tập mở (@def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-order-topology, @def:tmap-continuous-at, @prop:tsp-closure-limit-points). Từ các Chương 5 và 6, bạn cần tính compact qua các tập đóng, không gian Hausdorff và không gian thỏa tiên đề đếm được thứ nhất (@thm:tcpt-fip, @def:tcpt-hausdorff, @def:sax-first-countable, @thm:sax-sequence-lemma).
