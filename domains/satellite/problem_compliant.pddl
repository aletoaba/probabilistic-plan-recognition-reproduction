(define (problem satellite-problem)
  (:domain satellite)

  (:objects
    sat1
    inst1
    earth moon
  )

  (:init
    (satellite sat1)
    (instrument inst1)

    (direction earth)
    (direction moon)

    (on-board inst1 sat1)

    (supports inst1 moon)

    (pointing sat1 earth)

    (power-avail sat1)
  )

  (:goal
    (and
      (have-image moon)
    )
  )


(:metric minimize (total-cost))

)